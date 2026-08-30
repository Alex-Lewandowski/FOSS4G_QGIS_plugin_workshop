def classFactory(iface):

    from .basis import MyPlugin

    return MyPlugin(iface)