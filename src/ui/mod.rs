use bevy::prelude::*;

pub mod hud;
pub mod menu;

use hud::HudPlugin;
use menu::MenuPlugin;

pub struct UIPlugin;

impl Plugin for UIPlugin {
    fn build(&self, app: &mut App) {
        app.add_plugins((
            MenuPlugin,
            HudPlugin,
        ));
    }
}
