use bevy::prelude::*;
use crate::GameState;

pub struct MenuPlugin;

impl Plugin for MenuPlugin {
    fn build(&self, app: &mut App) {
        app.add_systems(OnEnter(GameState::MainMenu), (setup_menu_camera, setup_main_menu))
            .add_systems(Update, menu_input.run_if(in_state(GameState::MainMenu)))
            .add_systems(OnExit(GameState::MainMenu), cleanup_menu);
    }
}

#[derive(Component)]
struct MainMenu;

#[derive(Component)]
struct MenuCamera;

fn setup_menu_camera(mut commands: Commands) {
    commands.spawn((
        Camera2d,
        MenuCamera,
        MainMenu,
    ));
}

fn setup_main_menu(mut commands: Commands) {
    commands.spawn((
        MainMenu,
        Text::new("ICE AGE: THAW\n\nPress SPACE to Start"),
        Node {
            width: Val::Percent(100.0),
            height: Val::Percent(100.0),
            align_items: AlignItems::Center,
            justify_content: JustifyContent::Center,
            ..default()
        },
        TextFont {
            font_size: 40.0,
            ..default()
        },
        TextColor(Color::WHITE),
    ));
}

fn menu_input(
    keyboard: Res<ButtonInput<KeyCode>>,
    mut next_state: ResMut<NextState<GameState>>,
) {
    if keyboard.just_pressed(KeyCode::Space) {
        next_state.set(GameState::Playing);
    }
}

fn cleanup_menu(mut commands: Commands, menu_query: Query<Entity, With<MainMenu>>) {
    for entity in menu_query.iter() {
        commands.entity(entity).despawn_recursive();
    }
}
