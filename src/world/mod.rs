use bevy::prelude::*;
use rand::Rng;
use crate::GameState;
use crate::game::player::Player;
use crate::resources::GROUND_LEVEL;
use crate::entities::animals::{Animal, Mammoth, Wolf};

pub mod terrain;
pub mod weather;
pub mod day_night;

const GROUND_SPRITE_HEIGHT: f32 = 100.0;
const GROUND_Y: f32 = GROUND_LEVEL - GROUND_SPRITE_HEIGHT / 2.0; // Center of ground sprite
const TREE_SPACING: f32 = 300.0;
const CHUNK_SIZE: f32 = 1000.0;

#[derive(Component)]
pub struct Ground;

#[derive(Component)]
pub struct Tree;

#[derive(Component)]
pub struct Rock;

#[derive(Component)]
pub struct Ice;

#[derive(Component)]
pub struct WorldChunk {
    pub x_position: f32,
}

pub struct WorldPlugin;

impl Plugin for WorldPlugin {
    fn build(&self, app: &mut App) {
        app.add_systems(OnEnter(GameState::Playing), setup_world)
            .add_systems(Update, (
                manage_chunks,
                update_ground_tiles,
            ).run_if(in_state(GameState::Playing)));
    }
}

fn setup_world(mut commands: Commands, asset_server: Res<AssetServer>) {
    // Spawn sky gradient background
    commands.spawn((
        Sprite {
            color: Color::srgb(0.6, 0.7, 0.85), // Light blue sky
            custom_size: Some(Vec2::new(10000.0, 1000.0)),
            ..default()
        },
        Transform::from_xyz(0.0, 100.0, -10.0), // Far in the background
    ));

    // Spawn initial ground chunks
    for i in -2..=2 {
        spawn_ground_chunk(&mut commands, i as f32 * CHUNK_SIZE);
    }

    // Spawn initial scenery (trees, rocks, ice)
    spawn_scenery_in_chunk(&mut commands, &asset_server, -2.0 * CHUNK_SIZE);
    spawn_scenery_in_chunk(&mut commands, &asset_server, -1.0 * CHUNK_SIZE);
    spawn_scenery_in_chunk(&mut commands, &asset_server, 0.0);
    spawn_scenery_in_chunk(&mut commands, &asset_server, 1.0 * CHUNK_SIZE);
    spawn_scenery_in_chunk(&mut commands, &asset_server, 2.0 * CHUNK_SIZE);

    // Spawn initial animals
    spawn_animals_in_chunk(&mut commands, &asset_server, -2.0 * CHUNK_SIZE);
    spawn_animals_in_chunk(&mut commands, &asset_server, -1.0 * CHUNK_SIZE);
    spawn_animals_in_chunk(&mut commands, &asset_server, 0.0);
    spawn_animals_in_chunk(&mut commands, &asset_server, 1.0 * CHUNK_SIZE);
    spawn_animals_in_chunk(&mut commands, &asset_server, 2.0 * CHUNK_SIZE);
}

fn spawn_ground_chunk(commands: &mut Commands, x_pos: f32) {
    commands.spawn((
        Ground,
        WorldChunk { x_position: x_pos },
        Sprite {
            color: Color::srgb(0.5, 0.5, 0.5),
            custom_size: Some(Vec2::new(CHUNK_SIZE, 100.0)),
            ..default()
        },
        Transform::from_xyz(x_pos, GROUND_Y, 0.0),
    ));
}

fn spawn_scenery_in_chunk(commands: &mut Commands, asset_server: &Res<AssetServer>, chunk_x: f32) {
    let mut rng = rand::thread_rng();
    let num_objects = rng.gen_range(3..7); // 3-6 objects per chunk

    for i in 0..num_objects {
        let obj_x = chunk_x - CHUNK_SIZE / 2.0 + (i as f32 + rng.gen_range(0.0..1.0)) * (CHUNK_SIZE / num_objects as f32);
        let object_type = rng.gen_range(0..10);

        match object_type {
            0..=4 => {
                // Trees (50% chance) - tree is 64px tall, place bottom at ground level
                let tree_y = GROUND_LEVEL + 32.0; // ground surface + half tree height
                commands.spawn((
                    Tree,
                    WorldChunk { x_position: chunk_x },
                    Sprite {
                        image: asset_server.load("sprites/tree.png"),
                        custom_size: Some(Vec2::new(48.0, 64.0)),
                        ..default()
                    },
                    Transform::from_xyz(obj_x, tree_y, 0.5),
                ));
            }
            5..=7 => {
                // Rocks (30% chance) - rock is 32px tall, place bottom at ground level
                let rock_y = GROUND_LEVEL + 16.0; // ground surface + half rock height
                commands.spawn((
                    Rock,
                    WorldChunk { x_position: chunk_x },
                    Sprite {
                        image: asset_server.load("sprites/rock.png"),
                        custom_size: Some(Vec2::new(40.0, 32.0)),
                        ..default()
                    },
                    Transform::from_xyz(obj_x, rock_y, 0.5),
                ));
            }
            _ => {
                // Ice formations (20% chance) - ice is 40px tall, place bottom at ground level
                let ice_y = GROUND_LEVEL + 20.0; // ground surface + half ice height
                commands.spawn((
                    Ice,
                    WorldChunk { x_position: chunk_x },
                    Sprite {
                        image: asset_server.load("sprites/ice.png"),
                        custom_size: Some(Vec2::new(48.0, 40.0)),
                        ..default()
                    },
                    Transform::from_xyz(obj_x, ice_y, 0.5),
                ));
            }
        }
    }
}

fn spawn_animals_in_chunk(commands: &mut Commands, asset_server: &Res<AssetServer>, chunk_x: f32) {
    let mut rng = rand::thread_rng();
    let num_animals = rng.gen_range(1..3); // 1-2 animals per chunk

    for i in 0..num_animals {
        let animal_x = chunk_x + rng.gen_range(-CHUNK_SIZE / 2.0..CHUNK_SIZE / 2.0);
        let animal_type = rng.gen_range(0..10);

        match animal_type {
            0..=4 => {
                // Wolf (50% chance)
                let wolf_y = GROUND_LEVEL + 16.0; // wolf is 32px tall
                commands.spawn((
                    Animal {
                        velocity: Vec2::ZERO,
                        wander_timer: rng.gen_range(1.0..3.0),
                        wander_direction: rng.gen_range(-1.0..=1.0),
                        health: 50.0,
                    },
                    Wolf,
                    WorldChunk { x_position: chunk_x },
                    Sprite {
                        image: asset_server.load("sprites/wolf.png"),
                        custom_size: Some(Vec2::new(40.0, 32.0)),
                        ..default()
                    },
                    Transform::from_xyz(animal_x, wolf_y, 0.6),
                ));
            }
            _ => {
                // Mammoth (50% chance)
                let mammoth_y = GROUND_LEVEL + 28.0; // mammoth is 56px tall
                commands.spawn((
                    Animal {
                        velocity: Vec2::ZERO,
                        wander_timer: rng.gen_range(1.0..3.0),
                        wander_direction: rng.gen_range(-1.0..=1.0),
                        health: 100.0,
                    },
                    Mammoth,
                    WorldChunk { x_position: chunk_x },
                    Sprite {
                        image: asset_server.load("sprites/mammoth.png"),
                        custom_size: Some(Vec2::new(64.0, 56.0)),
                        ..default()
                    },
                    Transform::from_xyz(animal_x, mammoth_y, 0.6),
                ));
            }
        }
    }
}

fn manage_chunks(
    mut commands: Commands,
    asset_server: Res<AssetServer>,
    player_query: Query<&Transform, With<Player>>,
    chunk_query: Query<(Entity, &WorldChunk)>,
) {
    if let Ok(player_transform) = player_query.get_single() {
        let player_x = player_transform.translation.x;

        // Track which chunks exist
        let mut existing_chunks: Vec<f32> = chunk_query
            .iter()
            .map(|(_, chunk)| chunk.x_position)
            .collect();
        existing_chunks.sort_by(|a, b| a.partial_cmp(b).unwrap());
        existing_chunks.dedup();

        // Spawn new chunks ahead
        let rightmost_chunk = existing_chunks.iter().max_by(|a, b| a.partial_cmp(b).unwrap()).unwrap_or(&0.0);
        if player_x > rightmost_chunk - CHUNK_SIZE * 2.0 {
            let new_chunk_x = rightmost_chunk + CHUNK_SIZE;
            spawn_ground_chunk(&mut commands, new_chunk_x);
            spawn_scenery_in_chunk(&mut commands, &asset_server, new_chunk_x);
            spawn_animals_in_chunk(&mut commands, &asset_server, new_chunk_x);
        }

        // Spawn new chunks behind
        let leftmost_chunk = existing_chunks.iter().min_by(|a, b| a.partial_cmp(b).unwrap()).unwrap_or(&0.0);
        if player_x < leftmost_chunk + CHUNK_SIZE * 2.0 {
            let new_chunk_x = leftmost_chunk - CHUNK_SIZE;
            spawn_ground_chunk(&mut commands, new_chunk_x);
            spawn_scenery_in_chunk(&mut commands, &asset_server, new_chunk_x);
            spawn_animals_in_chunk(&mut commands, &asset_server, new_chunk_x);
        }

        // Despawn far away chunks
        for (entity, chunk) in chunk_query.iter() {
            let distance = (chunk.x_position - player_x).abs();
            if distance > CHUNK_SIZE * 3.0 {
                commands.entity(entity).despawn();
            }
        }
    }
}

fn update_ground_tiles(
    player_query: Query<&Transform, With<Player>>,
    mut ground_query: Query<&mut Transform, (With<Ground>, Without<Player>)>,
) {
    // Ground tiles don't need to move - the camera follows the player
    // This function is kept for potential future ground effects
}
