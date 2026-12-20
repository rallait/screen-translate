# -*- coding: utf-8 -*-
"""消息泵异常隔离：单条消息失败不影响后续，且泵一定被重新调度

用 object.__new__ 绕过 App.__init__，只替换 _handle 与 root，
因此这条用例不依赖 Tk，也不依赖键盘/鼠标钩子。
"""
import queue

import auto_translate as at


class FakeRoot:
    """只记录 after 调用，用来证明泵被重新排队"""

    def __init__(self):
        self.calls = []

    def after(self, delay, callback):
        self.calls.append((delay, callback))
        return "after-id"


def make_app(q, handler):
    app = object.__new__(at.App)
    app.root = FakeRoot()
    app._task_queue = q
    app._handle = handler
    app._handle_errors = 0
    return app


def test_drain_isolates_failing_message():
    q = queue.Queue()
    handled = []

    def handler(action, payload):
        if action == "boom":
            raise RuntimeError("模拟消息处理异常")
        handled.append(action)

    app = make_app(q, handler)
    for action in ("first", "boom", "third"):
        q.put((action, None))

    app._drain_tasks(q)

    assert handled == ["first", "third"]      # 抛异常的那条被跳过，后面的照常处理
    assert q.empty()                          # 队列仍被完整消费
    assert app._handle_errors == 1            # 异常被计数（会写进 app.log）


def test_poll_rearms_after_exception():
    q = queue.Queue()
    q.put(("boom", None))

    def handler(action, payload):
        raise RuntimeError("模拟消息处理异常")

    app = make_app(q, handler)
    app._poll()

    assert app._handle_errors == 1
    assert app.root.calls, "消息处理异常后消息泵必须重新排队"
    assert app.root.calls[0][0] == 40
