from mypyguiplusultra import PYXApp
from mypyguiplusultra.objects.cssom import StyleSheet
from mypyguiplusultra.core.util import Object
def warningSuppressor(msg_type, msg_log_context, msg_string): # Suppress warnings :)
    pass


def createPyxApp(globalStyleSheet = StyleSheet(), minimumWindowSize=(None, None), suppressQtWarnings=True, globalObject = Object(), windowIcon = None) -> PYXApp:
    from mypyguiplusultra.pyx.pyx_factory import setGlobalObject
    setGlobalObject(globalObject)
    
    
    app = PYXApp(globalStyleSheet, minimumWindowSize, windowIcon.attrs.source if windowIcon is not None else None)
    
    app.windowProvider.on.ready.wait()
    
    from time import sleep
    sleep(0.01)

    if suppressQtWarnings:
        from PySide6.QtCore import qInstallMessageHandler
        qInstallMessageHandler(warningSuppressor)
    return app
