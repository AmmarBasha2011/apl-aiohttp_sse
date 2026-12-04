# مكتبة aiohttp_sse للغة APL

مكتبة aiohttp_sse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aiohttp_sse`.

## التثبيت

```
عمار مكتبة تحميل aiohttp_sse
```

أو من داخل مشروعك:

```apl
استورد aiohttp_sse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aiohttp_sse`، فلازم تكون متسطبة:

```
pip install aiohttp-sse
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 9، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يوهتب_س_س_ريسبونس` | `aiohttp_sse.sse_response` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس` | `aiohttp_sse.EventSourceResponse` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس_إيقاف_ستريمينج` | `aiohttp_sse.EventSourceResponse.stop_streaming` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس_اكتب_يوف` | `aiohttp_sse.EventSourceResponse.write_eof` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس_انتظار` | `aiohttp_sse.EventSourceResponse.wait` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس_بريبار` | `aiohttp_sse.EventSourceResponse.prepare` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس_سيند` | `aiohttp_sse.EventSourceResponse.send` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس_هل_كونيكتيد` | `aiohttp_sse.EventSourceResponse.is_connected` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس_ينابل_كومبريسيون` | `aiohttp_sse.EventSourceResponse.enable_compression` | دالة |
| `يوهتب_س_يفينت_ساورك_ريسبونس_افتراضي_LAST_EVENT_هيدير` | `aiohttp_sse.EventSourceResponse.DEFAULT_LAST_EVENT_HEADER` | ثابت |
| `يوهتب_س_يفينت_ساورك_ريسبونس_افتراضي_PING_ينتيرفال` | `aiohttp_sse.EventSourceResponse.DEFAULT_PING_INTERVAL` | ثابت |
| `يوهتب_س_يفينت_ساورك_ريسبونس_افتراضي_SEND_مهلة` | `aiohttp_sse.EventSourceResponse.DEFAULT_SEND_TIMEOUT` | ثابت |
| `يوهتب_س_يفينت_ساورك_ريسبونس_افتراضي_سيباراتور` | `aiohttp_sse.EventSourceResponse.DEFAULT_SEPARATOR` | ثابت |
