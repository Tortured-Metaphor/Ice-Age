use bevy::prelude::*;
use crate::GameState;
use crate::game::player::PlayerSprite;
use crate::entities::animals::{Animal, Mammoth, Wolf};
use crate::resources::Score;

const ATTACK_RANGE: f32 = 60.0;
const ATTACK_DAMAGE: f32 = 25.0;

pub struct CombatPlugin;

impl Plugin for CombatPlugin {
    fn build(&self, app: &mut App) {
        app.add_systems(
            Update,
            (
                handle_attack_input,
                check_attack_hits,
                remove_dead_animals,
                update_attack_indicators,
            )
                .run_if(in_state(GameState::Playing)),
        );
    }
}

#[derive(Component)]
pub struct AttackCooldown {
    pub timer: f32,
}

fn handle_attack_input(
    keyboard: Res<ButtonInput<KeyCode>>,
    time: Res<Time>,
    mut player_query: Query<(Entity, &Transform, &Sprite, Option<&mut AttackCooldown>), With<PlayerSprite>>,
    mut commands: Commands,
) {
    if let Ok((entity, transform, sprite, mut cooldown)) = player_query.get_single_mut() {
        // Update cooldown timer
        let can_attack = if let Some(ref mut cd) = cooldown {
            cd.timer -= time.delta_secs();
            if cd.timer <= 0.0 {
                commands.entity(entity).remove::<AttackCooldown>();
                true
            } else {
                false
            }
        } else {
            true
        };

        // Handle attack input (X key)
        if keyboard.just_pressed(KeyCode::KeyX) {
            if can_attack {
                // Perform attack
                let attack_direction = if sprite.flip_x { -1.0 } else { 1.0 };
                let attack_position = transform.translation.x + (attack_direction * ATTACK_RANGE / 2.0);

                // Mark player as attacking (for cooldown)
                commands.entity(entity).insert(AttackCooldown { timer: 0.5 });

                // Spawn temporary attack indicator (optional visual feedback)
                commands.spawn((
                    AttackIndicator { lifetime: 0.1 },
                    Sprite {
                        color: Color::srgba(1.0, 0.0, 0.0, 0.5),
                        custom_size: Some(Vec2::new(ATTACK_RANGE, 10.0)),
                        ..default()
                    },
                    Transform::from_xyz(attack_position, transform.translation.y, 2.0),
                ));
            }
        }
    }
}

#[derive(Component)]
struct AttackIndicator {
    lifetime: f32,
}

fn check_attack_hits(
    player_query: Query<(&Transform, &Sprite), With<PlayerSprite>>,
    mut animal_query: Query<(&Transform, &mut Animal)>,
    attack_query: Query<&Transform, With<AttackIndicator>>,
) {
    if let Ok((_player_transform, _player_sprite)) = player_query.get_single() {
        for attack_transform in attack_query.iter() {
            for (animal_transform, mut animal) in animal_query.iter_mut() {
                let distance = (animal_transform.translation.x - attack_transform.translation.x).abs();

                if distance < ATTACK_RANGE {
                    // Hit!
                    animal.health -= ATTACK_DAMAGE;
                    println!("Hit animal! Health: {}", animal.health);
                }
            }
        }
    }
}

fn remove_dead_animals(
    mut commands: Commands,
    mut score: ResMut<Score>,
    mammoth_query: Query<(Entity, &Animal), With<Mammoth>>,
    wolf_query: Query<(Entity, &Animal), With<Wolf>>,
) {
    // Check mammoths
    for (entity, animal) in mammoth_query.iter() {
        if animal.health <= 0.0 {
            score.points += 100;
            println!("Mammoth killed! +100 points. Total: {}", score.points);
            commands.entity(entity).despawn();
        }
    }

    // Check wolves
    for (entity, animal) in wolf_query.iter() {
        if animal.health <= 0.0 {
            score.points += 50;
            println!("Wolf killed! +50 points. Total: {}", score.points);
            commands.entity(entity).despawn();
        }
    }
}

fn update_attack_indicators(
    time: Res<Time>,
    mut commands: Commands,
    mut indicator_query: Query<(Entity, &mut AttackIndicator, &mut Sprite)>,
) {
    for (entity, mut indicator, mut sprite) in indicator_query.iter_mut() {
        indicator.lifetime -= time.delta_secs();

        if indicator.lifetime <= 0.0 {
            commands.entity(entity).despawn();
        } else {
            // Fade out effect
            let alpha = indicator.lifetime / 0.1;
            sprite.color = Color::srgba(1.0, 0.0, 0.0, alpha * 0.5);
        }
    }
}
