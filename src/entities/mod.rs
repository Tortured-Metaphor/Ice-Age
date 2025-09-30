use bevy::prelude::*;

pub mod animals;
pub mod npcs;
pub mod items;

use animals::AnimalPlugin;

pub struct EntitiesPlugin;

impl Plugin for EntitiesPlugin {
    fn build(&self, app: &mut App) {
        app.add_plugins(AnimalPlugin);
    }
}
