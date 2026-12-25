package funkin.ui.options;

/**
 * The graphics options page. Reuses the layout of the preferences page.
 */
class GraphicsMenu extends PreferencesMenu
{
  override function createPrefItems():Void
  {
    createPrefItemCheckbox('Anti-Aliasing', 'When disabled, graphics look sharper and pixelated, but may run faster.', function(value:Bool):Void
    {
      Preferences.antialiasing = value;
    }, Preferences.antialiasing);
    createPrefItemCheckbox('Shaders', 'When disabled, visual effects are turned off. Improves performance on weak devices.', function(value:Bool):Void
    {
      Preferences.shaders = value;
    }, Preferences.shaders);
  }
}
