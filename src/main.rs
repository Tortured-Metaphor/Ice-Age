use bevy::prelude::*;

mod game;
mod world;
mod entities;
mod systems;
mod ui;
mod resources;

use game::GamePlugin;
use world::WorldPlugin;
use entities::EntitiesPlugin;
use systems::SystemsPlugin;
use ui::UIPlugin;
use resources::Score;

#[derive(Debug, Clone, Copy, Default, Eq, PartialEq, Hash, States)]
pub enum GameState {
    #[default]
    MainMenu,
    Playing,
    Paused,
    GameOver,
}

fn main() {
    App::new()
        .add_plugins(DefaultPlugins.set(WindowPlugin {
            primary_window: Some(Window {
                title: "Ice Age: Thaw".to_string(),
                resolution: (1280.0, 720.0).into(),
                resizable: false,
                ..default()
            }),
            ..default()
        }))
        .init_state::<GameState>()
        .init_resource::<Score>()
        .add_plugins((
            GamePlugin,
            WorldPlugin,
            EntitiesPlugin,
            SystemsPlugin,
            UIPlugin,
        ))
        .run();
}
