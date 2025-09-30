use bevy::prelude::*;

// Game constants
pub const GRAVITY: f32 = -980.0;
pub const PLAYER_SPEED: f32 = 200.0;
pub const PLAYER_JUMP_STRENGTH: f32 = 400.0;
pub const PLAYER_SIZE: Vec2 = Vec2::new(32.0, 48.0);
pub const GROUND_LEVEL: f32 = -250.0; // Top surface of the ground where player walks

// Game resources
#[derive(Resource, Default)]
pub struct GameTime {
    pub elapsed: f32,
    pub day_cycle: f32, // 0.0 to 1.0 (0 = midnight, 0.5 = noon)
}

#[derive(Resource)]
pub struct PlayerStats {
    pub health: f32,
    pub max_health: f32,
    pub hunger: f32,
    pub temperature: f32,
}

impl Default for PlayerStats {
    fn default() -> Self {
        Self {
            health: 100.0,
            max_health: 100.0,
            hunger: 100.0,
            temperature: 50.0,
        }
    }
}

#[derive(Resource, Default)]
pub struct Score {
    pub points: u32,
}
