# Ice Age: Thaw

A 2D side-scrolling survival platformer set during the Ice Age melt (~12,000 BCE). Play as a prehistoric hunter navigating a changing landscape, hunting megafauna, crafting tools, and surviving against both nature and rival tribes.

## Features

### Implemented
- **Main Menu**: Press SPACE to start
- **Player Movement**: WASD/Arrow Keys + SPACE to jump
- **Basic Physics**: Gravity and ground collision
- **Camera System**: Follows player with smooth tracking
- **Infinite Scrolling World**: Chunk-based procedural generation with trees, rocks, and ice formations
- **8-Bit Pixel Art**: Custom caveman sprite with spear
- **Combat System**: Spear attack with X key, cooldown system, and fade effects
- **Hunting**: Mammoths (100 points) and wolves (50 points) with wandering AI
- **Scoring System**: Track your hunting success with on-screen score display

### Planned
- **Advanced Combat**: Ranged attacks (bow, thrown spears) and combos
- **More Animals**: Saber-tooths, giant sloths, and other megafauna
- **Crafting**: Gather resources to craft weapons, tools, and clothing
- **Survival**: Manage hunger, temperature, and health
- **Taming**: Befriend animals like wolves for companionship
- **Dynamic Environment**: Ice melts progressively, revealing new areas
- **Weather System**: Blizzards, rain, clear skies
- **Day/Night Cycle**: Different animals and dangers at night
- **Chiptune Music**: Tribal drums and atmospheric soundscapes

## Controls

- **Movement**: A/D or Arrow Keys (Left/Right)
- **Jump**: W or Space
- **Attack**: X (spear thrust)
- **Pause**: ESC (planned)

## Technology Stack

- **Engine**: [Bevy](https://bevyengine.org/) 0.15
- **Physics**: bevy_rapier2d
- **Audio**: bevy_kira_audio
- **UI**: bevy_egui
- **Language**: Rust

## Building & Running

### Prerequisites
- Rust (latest stable) - [Install Rust](https://rustup.rs/)

### Build
```bash
cargo build --release
```

### Run
```bash
cargo run --release
```

For development (faster compile, slower runtime):
```bash
cargo run
```

## Project Structure

```
src/
├── main.rs           # Entry point, app setup
├── resources.rs      # Game constants and resources
├── game/             # Gameplay mechanics
│   ├── player.rs     # Player movement and actions
│   ├── combat.rs     # Spear attack system with cooldowns
│   ├── hunting.rs    # Animal tracking (planned)
│   ├── crafting.rs   # Item creation (planned)
│   └── survival.rs   # Hunger, temperature, health (planned)
├── world/            # Environment
│   ├── mod.rs        # Chunk-based world generation
│   ├── terrain.rs    # Level generation (planned)
│   ├── weather.rs    # Weather system (planned)
│   └── day_night.rs  # Time cycle (planned)
├── entities/         # Game objects
│   ├── animals.rs    # Mammoth and wolf AI with wandering behavior
│   ├── npcs.rs       # Rival tribes (planned)
│   └── items.rs      # Weapons, resources (planned)
├── systems/          # Core systems
│   ├── camera.rs     # Camera following player
│   ├── physics.rs    # Collision (planned)
│   ├── animation.rs  # Sprite animations (planned)
│   └── input.rs      # Input handling (planned)
└── ui/               # User interface
    ├── menu.rs       # Main menu screen
    └── hud.rs        # Score display HUD
```

## Game Design

### Core Loop
1. Hunt animals for food and resources
2. Gather plants, wood, stone
3. Craft better weapons and gear
4. Explore new territories as ice melts
5. Fight off predators and rival tribes
6. Complete story objectives
7. Upgrade skills and equipment

### Inspired By
- **Far Cry Primal**: Prehistoric survival and hunting
- **Spelunky**: Tight platformer controls
- **The Way**: Cinematic pixel art
- **Canabalt**: Smooth 2D running mechanics

## Development Roadmap

- [x] Phase 1: Core engine + player movement
- [x] Phase 2: Basic combat + multiple enemy types (mammoths, wolves)
- [x] Phase 3: Hunting mechanics + animal AI with wandering behavior
- [x] Infinite scrolling world with procedural generation
- [x] Scoring system with HUD display
- [ ] Phase 4: Crafting + inventory system
- [ ] Phase 5: World generation + ice melt mechanic
- [ ] Phase 6: Survival stats + weather
- [ ] Phase 7: UI/UX polish + more pixel art assets
- [ ] Phase 8: Audio + music
- [ ] Phase 9: Story missions + progression
- [ ] Phase 10: Testing + balancing

## License

See LICENSE file for details.

## Contributing

This is a game development project. Contributions welcome!

---

*Navigate the thawing world. Hunt to survive. Become legend.*
