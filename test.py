import pywhatkit
import datetime

now = datetime.datetime.now()

hour = now.hour
minute = now.minute + 2

import datetime

now = datetime.datetime.now()

hour = now.hour
minute = now.minute + 2

pywhatkit.sendwhatmsg(
    phone,
    message,
    hour,
    minute
)