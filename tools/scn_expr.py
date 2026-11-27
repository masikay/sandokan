"""Condition expressions for .scn files: parser, evaluator, identifier collector.

Grammar (all keywords lowercase):

    expr   := and ('or' and)*
    and    := not ('and' not)*
    not    := 'not' not | atom
    atom   := '(' expr ')'
            | 'relation' PERSON OP NUMBER
            | 'mood' FACTION OP NUMBER
            | 'debt' DN '==' WORD              (state: open, paid, broken, converted)
            | NAME 'in' LITERAL (',' LITERAL)*
            | NAME OP LITERAL
            | NAME                              (true when 'true' or a positive number)
    OP     := '==' | '!=' | '>=' | '<=' | '>' | '<'
    LITERAL:= WORD | NUMBER | "string"
"""
import re

TOKEN = re.compile(r'\s*(==|!=|>=|<=|>|<|\(|\)|,|"[^"]*"|[+-]?\d+|[A-Za-z_][A-Za-z0-9_]*)')
OPS = {"==", "!=", ">=", "<=", ">", "<"}
RESERVED = {"and", "or", "not", "in", "relation", "mood", "debt"}
PEOPLE = {"kirana", "marianna", "brooke", "harcourt", "sandokan", "yanez",
          "mak_tijah", "hallam", "ismail"}
FACTIONS = {"families", "hawks", "bugis", "fleet"}


class ExprError(Exception):
    pass


def tokenize(text):
    pos, out = 0, []
    text = text.strip()
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m:
            raise ExprError(f"unexpected character in: {text[pos:pos + 10]!r}")
        out.append(m.group(1))
        pos = m.end()
        while pos < len(text) and text[pos].isspace():
            pos += 1
    return out


class Parser:
    def __init__(self, text):
        self.toks = tokenize(text)
        self.i = 0
        self.names = set()
        self.ast = self.expr()
        if self.i != len(self.toks):
            raise ExprError(f"unexpected token: {self.toks[self.i]!r}")

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def take(self, expect=None):
        t = self.peek()
        if t is None:
            raise ExprError("incomplete expression")
        if expect is not None and t != expect:
            raise ExprError(f"expected {expect!r}, found {t!r}")
        self.i += 1
        return t

    def expr(self):
        node = self.and_()
        while self.peek() == "or":
            self.take()
            node = ("or", node, self.and_())
        return node

    def and_(self):
        node = self.not_()
        while self.peek() == "and":
            self.take()
            node = ("and", node, self.not_())
        return node

    def not_(self):
        if self.peek() == "not":
            self.take()
            return ("not", self.not_())
        return self.atom()

    def literal(self):
        t = self.take()
        if t in OPS or t in {"(", ")", ","}:
            raise ExprError(f"value expected, found {t!r}")
        if t.startswith('"'):
            return t[1:-1]
        if re.fullmatch(r"[+-]?\d+", t):
            return int(t)
        return t

    def op(self):
        t = self.take()
        if t not in OPS:
            raise ExprError(f"operator expected, found {t!r}")
        return t

    def atom(self):
        t = self.peek()
        if t == "(":
            self.take()
            node = self.expr()
            self.take(")")
            return node
        if t == "relation":
            self.take()
            who = self.take()
            if who not in PEOPLE:
                raise ExprError(f"unknown person: {who}")
            op = self.op()
            return ("relation", who, op, self.literal())
        if t == "mood":
            self.take()
            fac = self.take()
            if fac not in FACTIONS:
                raise ExprError(f"unknown faction: {fac}")
            op = self.op()
            return ("mood", fac, op, self.literal())
        if t == "debt":
            self.take()
            dn = self.take()
            if not re.fullmatch(r"D(1[0-8]|[1-9])", dn):
                raise ExprError(f"unknown debt: {dn}")
            self.take("==")
            return ("debt", dn, self.literal())
        if t is None or t in RESERVED or t in OPS or t in {")", ","}:
            raise ExprError(f"name expected, found {t!r}")
        name = self.take()
        self.names.add(name)
        if self.peek() == "in":
            self.take()
            vals = [self.literal()]
            while self.peek() == ",":
                self.take()
                vals.append(self.literal())
            return ("in", name, vals)
        if self.peek() in OPS:
            op = self.op()
            return ("cmp", name, op, self.literal())
        return ("flag", name)


def parse(text):
    p = Parser(text)
    return p.ast, p.names


def _num(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return None


def _compare(a, op, b):
    na, nb = _num(a), _num(b)
    if na is not None and nb is not None:
        a, b = na, nb
    else:
        a, b = ("" if a is None else str(a)), str(b)
    return {"==": a == b, "!=": a != b,
            ">=": a >= b if type(a) == type(b) else False,
            "<=": a <= b if type(a) == type(b) else False,
            ">": a > b if type(a) == type(b) else False,
            "<": a < b if type(a) == type(b) else False}[op]


def evaluate(node, st):
    """st has: vars (dict), relations (dict), moods (dict), debts (dict)."""
    kind = node[0]
    if kind == "or":
        return evaluate(node[1], st) or evaluate(node[2], st)
    if kind == "and":
        return evaluate(node[1], st) and evaluate(node[2], st)
    if kind == "not":
        return not evaluate(node[1], st)
    if kind == "relation":
        return _compare(st["relations"].get(node[1], 0), node[2], node[3])
    if kind == "mood":
        return _compare(st["moods"].get(node[1], 2), node[2], node[3])
    if kind == "debt":
        d = st["debts"].get(node[1])
        return (d["state"] if d else "absent") == node[2]
    if kind == "in":
        v = st["vars"].get(node[1])
        return str(v) in {str(x) for x in node[2]}
    if kind == "cmp":
        return _compare(st["vars"].get(node[1]), node[2], node[3])
    if kind == "flag":
        v = st["vars"].get(node[1])
        if isinstance(v, bool):
            return v
        if isinstance(v, int):
            return v > 0
        return str(v) == "true"
    raise ExprError(f"unknown node: {kind}")
