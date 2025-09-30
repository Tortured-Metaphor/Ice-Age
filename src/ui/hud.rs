use bevy::prelude::*;
use crate::GameState;
use crate::resources::Score;

pub struct HudPlugin;

impl Plugin for HudPlugin {
    fn build(&self, app: &mut App) {
        app.add_systems(OnEnter(GameState::Playing), setup_hud)
            .add_systems(Update, update_score_display.run_if(in_state(GameState::Playing)))
            .add_systems(OnExit(GameState::Playing), cleanup_hud);
    }
}

#[derive(Component)]
struct ScoreText;

#[derive(Component)]
struct HudCamera;

fn setup_hud(mut commands: Commands) {
    // Spawn score text (no separate camera needed - UI uses the main camera)
    commands.spawn((
        ScoreText,
        Text::new("Score: 0"),
        TextFont {
            font_size: 32.0,
            ..default()
        },
        TextColor(Color::WHITE),
        Node {
            position_type: PositionType::Absolute,
            top: Val::Px(10.0),
            right: Val::Px(10.0),
            ..default()
        },
    ));
}

fn update_score_display(
    score: Res<Score>,
    mut query: Query<&mut Text, With<ScoreText>>,
) {
    if score.is_changed() {
        for mut text in query.iter_mut() {
            text.0 = format!("Score: {}", score.points);
        }
    }
}

fn cleanup_hud(
    mut commands: Commands,
    score_query: Query<Entity, With<ScoreText>>,
) {
    for entity in score_query.iter() {
        commands.entity(entity).despawn();
    }
}
