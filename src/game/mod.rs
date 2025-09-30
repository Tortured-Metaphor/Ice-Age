use bevy::prelude::*;

pub mod player;
pub mod combat;
pub mod hunting;
pub mod crafting;
pub mod survival;

use player::PlayerPlugin;
use combat::CombatPlugin;

pub struct GamePlugin;

impl Plugin for GamePlugin {
    fn build(&self, app: &mut App) {
        app.add_plugins((
            PlayerPlugin,
            CombatPlugin,
        ));
    }
}
