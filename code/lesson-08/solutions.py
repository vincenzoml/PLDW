"""Lecture 8, exercise 2: call by name. A solution.

A parameter is bound to its argument, not computed, together with the
caller's environment: a Thunk. It is computed each time the body uses it, in
the store of that moment. In `twice(n * 10)` the argument is computed twice,
once for each use of `x`.

The syntax, the AST and the domains are imported from functions.py: only
evaluate changes, and execute with it, because execute calls evaluate. Run
with `python3 solutions.py`.
"""

from __future__ import annotations

from dataclasses import dataclass

from functions import (
    Apply,
    Assign,
    Bool,
    Closure,
    Command,
    Environment,
    EVal,
    Expression,
    FunctionApp,
    FunctionDecl,
    IfElse,
    IfExpr,
    Let,
    Loc,
    Number,
    Operator,
    Print,
    Sequence,
    State,
    Var,
    VarDecl,
    While,
    access,
    allocate,
    bind,
    check_arguments,
    create_initial_env,
    empty_state,
    lookup,
    parse_program,
    show,
    update,
)


# --- A parameter stands for an expression not computed yet ---------------------------


@dataclass(frozen=True)
class Thunk:
    expr: Expression
    env: Environment  # the caller's: the argument was written there


def evaluate(ast: Expression, env: Environment, state: State) -> EVal:
    match ast:
        case Number(value) | Bool(value):
            return value
        case Var(name):
            match lookup(env, name):
                case Loc() as loc:
                    return access(state, loc)
                case int() | bool() as value:
                    return value
                case Thunk(expr, thunk_env):  # computed now, at each use
                    return evaluate(expr, thunk_env, state)
                case _:
                    raise ValueError(f"{name} is not a value")
        case Apply(op, args):
            values = [evaluate(arg, env, state) for arg in args]
            match lookup(env, op):
                case Operator(type=(expected_types, _), fn=fn):
                    check_arguments(op, expected_types, values)
                    return fn(values)
                case _:
                    raise ValueError(f"{op} is not an operator")
        case Let(name, definition, body):
            value = evaluate(definition, env, state)
            return evaluate(body, bind(env, name, value), state)
        case IfExpr(cond, then_branch, else_branch):
            if evaluate_condition(cond, env, state):
                return evaluate(then_branch, env, state)
            return evaluate(else_branch, env, state)
        case FunctionApp(name, args):
            closure = lookup(env, name)
            if not isinstance(closure, Closure):
                raise ValueError(f"{name} is not a function")
            function = closure.function
            if len(args) != len(function.params):
                raise ValueError(
                    f"Function {name} expects {len(function.params)} arguments, got {len(args)}"
                )
            call_env = bind(closure.env, function.name, closure)
            for param, arg in zip(function.params, args):
                call_env = bind(call_env, param, Thunk(arg, env))  # not computed
            return evaluate(function.body, call_env, state)


def evaluate_condition(cond: Expression, env: Environment, state: State) -> bool:
    value = evaluate(cond, env, state)
    if type(value) is not bool:
        raise ValueError(f"Condition must be a boolean, got {show(value)}")
    return value


def execute_block(block: Sequence, env: Environment, state: State) -> State:
    _, new_state = execute_sequence(block, env, state)
    return State(store=new_state.store, next_loc=state.next_loc)


def execute_while_by_recursion(
    cond: Expression, body: Sequence, env: Environment, state: State
) -> State:
    if evaluate_condition(cond, env, state):
        return execute_while_by_recursion(cond, body, env, execute_block(body, env, state))
    return state


def execute(command: Command, env: Environment, state: State) -> tuple[Environment, State]:
    match command:
        case VarDecl(name, expr):
            loc, state = allocate(state, evaluate(expr, env, state))
            return bind(env, name, loc), state
        case Assign(name, expr):
            loc = lookup(env, name)
            if not isinstance(loc, Loc):
                raise ValueError(f"{name} is not a variable")
            return env, update(state, loc, evaluate(expr, env, state))
        case Print(expr):
            print(show(evaluate(expr, env, state)))
            return env, state
        case IfElse(cond, then_branch, else_branch):
            if evaluate_condition(cond, env, state):
                return env, execute_block(then_branch, env, state)
            return env, execute_block(else_branch, env, state)
        case While(cond, body):
            return env, execute_while_by_recursion(cond, body, env, state)
        case FunctionDecl(name):
            return bind(env, name, Closure(command, env)), state


def execute_sequence(
    sequence: Sequence, env: Environment, state: State
) -> tuple[Environment, State]:
    env, state = execute(sequence.first, env, state)
    if sequence.rest is None:
        return env, state
    return execute_sequence(sequence.rest, env, state)


def run(text: str) -> None:
    execute_sequence(parse_program(text), create_initial_env(), empty_state())


if __name__ == "__main__":
    for src in [
        "function f(x) = 0; print f(1 / 0)",
        "function twice(x) = x + x; var n = 1; print twice(n * 10)",
        "var k = 1; function f(x) = let k = 100 in x; print f(k)",
        "function fact(n) = if n == 0 then 1 else n * fact(n - 1) endif; print fact(5)",
    ]:
        print(f"\n{src}")
        try:
            run(src)
        except ValueError as e:
            print(e)
