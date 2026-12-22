from tmdbhelper.lib.addon.plugin import get_condvisibility, get_infolabel
from jurialmunkey.parser import try_int
from jurialmunkey.window import get_property


# Kodi can destroy a Python window between Window(id) and getProperty().
PYTHON_WINDOW_IDS = range(13000, 13100)

CV_USE_LOCAL_CONTAINER = "Skin.HasSetting(TMDbHelper.UseLocalWidgetContainer)"


CV_USE_LISTITEM = (
    "!Skin.HasSetting(TMDbHelper.ForceWidgetContainer) + "
    "!Window.IsActive(script-tmdbhelper-recommendations.xml) + ["
    "!Skin.HasSetting(TMDbHelper.UseLocalWidgetContainer) | String.IsEmpty(Window.Property(TMDbHelper.WidgetContainer))] + ["
    "Window.IsVisible(movieinformation) | "
    "Window.IsVisible(musicinformation) | "
    "Window.IsVisible(songinformation) | "
    "Window.IsVisible(addoninformation) | "
    "Window.IsVisible(pvrguideinfo) | "
    "Window.IsVisible(tvchannels) | "
    "Window.IsVisible(tvguide)]")


def get_container_item(container, is_listitem):
    return 'ListItem.' if is_listitem else f'{container}ListItem({{}}).'


def container_item(container='Container.'):
    return get_container_item(container, get_condvisibility(CV_USE_LISTITEM))


def container(widget_id=''):
    return f'Container({widget_id}).' if widget_id else 'Container.'


def python_window_property(window_id, key):
    return get_infolabel(f'Window({window_id}).Property(TMDbHelper.{key})')


def widget_id(window_id):
    window_id = window_id if get_condvisibility(CV_USE_LOCAL_CONTAINER) else None
    if window_id in PYTHON_WINDOW_IDS:
        return try_int(python_window_property(window_id, 'WidgetContainer'))
    return get_property('WidgetContainer', window_id=window_id, is_type=int)
