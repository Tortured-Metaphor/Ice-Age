use bevy::prelude::*;
use rand::Rng;
use crate::GameState;
use crate::resources::GROUND_LEVEL;

#[derive(Component)]
pub struct Animal {
    pub velocity: Vec2,
    pub wander_timer: f32,
    pub wander_direction: f32,
    pub health: f32,
}

#[derive(Component)]
pub struct Mammoth;

#[derive(Component)]
pub struct Wolf;

pub struct AnimalPlugin;

impl Plugin for AnimalPlugin {
    fn build(&self, app: &mut App) {
        app.add_systems(
            Update,
            (
                animal_wander_ai,
                apply_animal_movement,
                flip_animal_sprite,
            )
                .run_if(in_state(GameState::Playing)),
        );
    }
}

fn animal_wander_ai(
    time: Res<Time>,
    mut animal_query: Query<&mut Animal>,
) {
    for mut animal in animal_query.iter_mut() {
        animal.wander_timer -= time.delta_secs();

        if animal.wander_timer <= 0.0 {
            // Change direction randomly
            let mut rng = rand::thread_rng();
            animal.wander_direction = rng.gen_range(-1.0..=1.0);
            animal.wander_timer = rng.gen_range(1.0..3.0);
        }

        // Set velocity based on wander direction
        let speed = 50.0;
        animal.velocity.x = animal.wander_direction * speed;
    }
}

fn apply_animal_movement(
    time: Res<Time>,
    mut animal_query: Query<(&mut Transform, &Animal)>,
) {
    for (mut transform, animal) in animal_query.iter_mut() {
        transform.translation.x += animal.velocity.x * time.delta_secs();

        // Keep on ground
        transform.translation.y = GROUND_LEVEL + 24.0; // Approximate center height
    }
}

fn flip_animal_sprite(
    mut animal_query: Query<(&Animal, &mut Sprite)>,
) {
    for (animal, mut sprite) in animal_query.iter_mut() {
        if animal.velocity.x < -0.1 {
            sprite.flip_x = true;
        } else if animal.velocity.x > 0.1 {
            sprite.flip_x = false;
        }
    }
}
