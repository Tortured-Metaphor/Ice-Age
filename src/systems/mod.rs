use bevy::prelude::*;

pub mod physics;
pub mod animation;
pub mod camera;
pub mod input;

use camera::CameraPlugin;

pub struct SystemsPlugin;

impl Plugin for SystemsPlugin {
    fn build(&self, app: &mut App) {
        app.add_plugins(CameraPlugin);
    }
}
