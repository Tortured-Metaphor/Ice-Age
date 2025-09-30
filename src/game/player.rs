use bevy::prelude::*;
use crate::resources::*;
use crate::GameState;

#[derive(Component)]
pub struct Player {
    pub velocity: Vec2,
    pub is_grounded: bool,
}

#[derive(Component)]
pub struct PlayerSprite;

pub struct PlayerPlugin;

impl Plugin for PlayerPlugin {
    fn build(&self, app: &mut App) {
        app.add_systems(OnEnter(GameState::Playing), spawn_player)
            .add_systems(
                Update,
                (
                    player_movement,
                    apply_gravity,
                    update_player_position,
                    flip_sprite,
                )
                    .run_if(in_state(GameState::Playing)),
            );
    }
}

fn spawn_player(mut commands: Commands, asset_server: Res<AssetServer>) {
    // Spawn player entity with caveman sprite
    commands.spawn((
        Player {
            velocity: Vec2::ZERO,
            is_grounded: false,
        },
        PlayerSprite,
        Sprite {
            image: asset_server.load("sprites/caveman.png"),
            custom_size: Some(PLAYER_SIZE),
            ..default()
        },
        Transform::from_xyz(0.0, GROUND_LEVEL + PLAYER_SIZE.y / 2.0, 1.0),
    ));
}

fn player_movement(
    keyboard: Res<ButtonInput<KeyCode>>,
    mut player_query: Query<&mut Player>,
) {
    if let Ok(mut player) = player_query.get_single_mut() {
        // Horizontal movement
        let mut direction = 0.0;
        if keyboard.pressed(KeyCode::KeyA) || keyboard.pressed(KeyCode::ArrowLeft) {
            direction -= 1.0;
        }
        if keyboard.pressed(KeyCode::KeyD) || keyboard.pressed(KeyCode::ArrowRight) {
            direction += 1.0;
        }
        player.velocity.x = direction * PLAYER_SPEED;

        // Jumping
        if (keyboard.just_pressed(KeyCode::Space) || keyboard.just_pressed(KeyCode::KeyW))
            && player.is_grounded
        {
            player.velocity.y = PLAYER_JUMP_STRENGTH;
            player.is_grounded = false;
        }
    }
}

fn apply_gravity(time: Res<Time>, mut player_query: Query<&mut Player>) {
    if let Ok(mut player) = player_query.get_single_mut() {
        if !player.is_grounded {
            player.velocity.y += GRAVITY * time.delta_secs();
        }
    }
}

fn update_player_position(
    time: Res<Time>,
    mut player_query: Query<(&mut Player, &mut Transform)>,
) {
    if let Ok((mut player, mut transform)) = player_query.get_single_mut() {
        // Update position
        transform.translation.x += player.velocity.x * time.delta_secs();
        transform.translation.y += player.velocity.y * time.delta_secs();

        // Simple ground collision
        let ground_y = GROUND_LEVEL + PLAYER_SIZE.y / 2.0;
        if transform.translation.y <= ground_y {
            transform.translation.y = ground_y;
            player.velocity.y = 0.0;
            player.is_grounded = true;
        }
    }
}

fn flip_sprite(
    mut player_query: Query<(&Player, &mut Sprite), With<PlayerSprite>>,
) {
    if let Ok((player, mut sprite)) = player_query.get_single_mut() {
        // Flip sprite based on movement direction
        if player.velocity.x < 0.0 {
            sprite.flip_x = true;
        } else if player.velocity.x > 0.0 {
            sprite.flip_x = false;
        }
    }
}
