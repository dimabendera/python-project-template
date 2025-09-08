import sys
import datetime
import ujson
import functools
import traceback


def error_decorator(queue="error"):
    """
    https://stackoverflow.com/questions/42043226/using-a-coroutine-as-decorator
    """
    def wrapper(callback):
        @functools.wraps(callback)
        async def error_wrapper(ch, method, properties, body):
            try:
                return await callback(ch, method, properties, body)
            except Exception:
                error_message = str(sys.exc_info())
                traceback.print_exc()
                body = ujson.loads(body)
                body["error"] = error_message
                body["exchange"] = method.exchange
                body['timestamp'] = str(datetime.datetime.now().timestamp())
                body["queue"] = method.routing_key
                ch.basic_publish(exchange=method.exchange,
                                 routing_key=queue,
                                 body=ujson.dumps(body))
                ch.basic_ack(delivery_tag=method.delivery_tag)
            wrapper.__name__ = callback.__name__

        return error_wrapper

    return wrapper
