---
title: "44.00 Fortnite Ecosystem Updates and Release Notes"
slug: "44-00-fortnite-ecosystem-updates-and-release-notes"
url: "https://dev.epicgames.com/documentation/fortnite/44-00-fortnite-ecosystem-updates-and-release-notes?lang=en-us"
locale: "en-us"
updated_at: "2026-12-06T00:30:05.664+00:00"
---

# 44.00 Fortnite Ecosystem Updates and Release Notes

> Find out what's new with the 44.00 release of Fortnite on December 5, 2026!

With UEFN 44.00, you can create playable characters with custom outfits and generate and refine 3D assets including outfits with Unreal Canvas. Agentic workflows get more powerful, work with your preferred AI coding agent inside the editor and expanded Python scripting enables you to automate more of your workflow. We’ve also added templates for in-island shops and Passes to fab to  help you get started with in-island transactions faster.

## Create Custom Playable Characters

Starting today, you can create custom player character outfits in Unreal Editor for Fortnite (UEFN), so you can build games around your own heroes, mascots, and protagonists. With the new Fort Player Template and Cosmetic API, you can edit and customize characters in your islands in new ways:

- **Replace the player character's outfit.** Enable the player to play as a specific character in your game by setting a custom outfit as the player character, instead of the Fortnite Outfit a player has equipped. Custom player outfits are production-ready, so you can publish islands that use them today.
- **Import your own mesh.** Use a skeletal mesh skinned to the Fortnite skeleton and set it up as a custom character outfit with Verse. To generate one instead, see Unreal Canvas below.
- **Configure how characters move.** With Verse or the character prefab, you can tune walking, sprinting, jumping, gliding, and more to suit your genre, from fast-paced platformers to slow, tense horror.
- **Apply custom outfits to NPCs (Experimental).** Give NPCs made from the new guard template a custom outfit, so enemies, allies, and supporting characters match the look and feel of your island. As with all Experimental features, you can't publish islands using this feature yet.

This update also changes how engagement payout eligibility works for developers using custom player characters. Read our [blog post](https://www.fortnite.com/news/custom-player-character-outfits-are-now-available-in-uefn) for all the details.

Get started with the following guides:

- [Custom Fortnite Outfits](https://dev.epicgames.com/documentation/fortnite/custom-fortnite-outfits-in-fortnite)
- [Outfits with the Cosmetic API](https://dev.epicgames.com/documentation/fortnite/outfits-with-the-cosmetic-api-in-fortnite)
- [Create a Character Template](https://dev.epicgames.com/documentation/fortnite/create-a-character-template-in-fortnite)
- [Modify Character Prefab Mechanics](https://dev.epicgames.com/documentation/fortnite/modify-character-prefab-mechanics-in-fortnite)
- [Cosmetic Loadout Components](https://dev.epicgames.com/documentation/fortnite/cosmetic-loadout-components-in-fortnite)
- [Create a Custom Outfit with Canvas](https://dev.epicgames.com/documentation/fortnite/create-a-custom-outfit-with-canvas-in-fortnite)

## Apply Custom Outfits to NPCs (Experimental)

You can also give NPCs made from the new guard template a custom outfit, so enemies, allies, and supporting characters match the look and feel of your island. As with all Experimental features, you can't publish islands using this feature yet.

## Unreal Canvas

Unreal Canvas is a new AI-assisted workspace built into UEFN. Explore ideas and bring your creations straight into your project without switching between external applications.

*[Video: kaltura V_j5a185]*

- **Generate 3D assets.** Create characters, props, and environment assets from text prompts or reference images, then refine them in the editor.
- **Create custom outfits.** Describe a character in a text prompt or start from reference images, and Unreal Canvas provides an iterative workflow to generate a character mesh and fits it to the Fortnite skeleton. No modeling or rigging required. The result is a custom outfit, ready to use on your characters.
- **Use included models or your own.** Included models, such as Nano Banana 2 for images and Tripo3D for 3D meshes, come with a monthly generation allowance. You can also bring your own API keys to connect your preferred models.

To learn more, see [UEFN Canvas](https://dev.epicgames.com/documentation/fortnite/uefn-canvas-in-fortnite) and [Create a Custom Outfit with Canvas](https://dev.epicgames.com/documentation/fortnite/create-a-custom-outfit-with-canvas-in-fortnite).

## Unreal Assistant

**Unreal Assistant** lets you work with your preferred AI coding agent — including Claude Code, Codex, Cursor, or OpenCode — directly within UEFN. This integrated in-editor experience enables agentic development workflows and supports intuitive interactions such as dragging and dropping assets directly into the chat.

To learn more, see [Run External AI Agents in the Unreal Assistant Panel](https://dev.epicgames.com/documentation/fortnite/run-external-ai-agents-in-the-unreal-assistant-panel-in-fortnite).

## Expanded Python Scripting

With 44.00, we've expanded **Python scripting** support, with more of the editor now exposed through Python APIs, including character animation, modeling, Scene Graph, and Sequencer. This gives you greater flexibility to automate tasks, customize tools, and streamline workflows, whether you're writing scripts yourself or working with an AI agent. Our long-term goal is to make the editor entirely scriptable, unlocking new opportunities for automation and customization.

To learn more about Python, see Python Tools in UEFN.

## Shop and Pass Templates Now on Fab

*[Video: kaltura V_eLt374]*

In-Island Transaction Shop and Pass templates are now available on Fab as free downloads. Start with a readymade shop and VIP Pass, add your items, and start selling with in-island transactions. The purchase flow, entitlement grants, and claim flows are already set up, so you can focus on what you sell, not on building the logic behind it.

- **Shop template:** One Verse device configures the shop menu — catalog items, categories, and visual styles. The menu includes multiple page layouts, discounts, and live countdowns, plus badges that spotlight new items and limited-time offers. Each item grants an entitlement when purchased, and you decide what that unlocks in your game.
- **Pass template:** A progression menu with free and premium reward tracks across level ranges, claim flows, and a countdown timer. Connect your own progression system through a second configuration device while its points drive progress through the pass.
- **Customize the look:** Restyle with themes and prebuilt materials. To go further, use the included skills with the UEFN MCP server and your AI agent of choice to generate new themes, materials, items, and entitlements. You can also edit the widgets or add your own materials directly in UEFN.

Test the full flow in test mode without spending V-Bucks.

To get started, [download the templates on Fab](https://www.fab.com/sellers/Epic%20Games?asset_formats=uefn-source).

## Compare and Track Your In-Island Transactions

Measure how your in-island transactions are performing with two new updates in the Creator Portal.

- [Monetization Benchmarks](https://dev.epicgames.com/documentation/fortnite/account-level-monetization-in-fortnite#benchmarks)**:** Compare your conversion rate, average revenue per daily active user (ARPDAU), and average revenue per paying user (ARPPU) with top islands in your genre. You can find benchmarks in the Monetization tab.
- **Custom Date Ranges:** Look back up to six months to compare an offer’s performance. You can set a custom date range in the Projects Analytics tab.

To learn more, see [Using Creator Portal](https://dev.epicgames.com/documentation/fortnite/using-creator-portal-in-fortnite-creative).

## Skeletal Meshes as Mesh Components

In projects with Scene Graph, you can now add skeletal meshes to entities as components and publish islands that use them, without turning on Scene Graph Animation (Experimental). Unless Scene Graph Animation is on, skeletal mesh components display the reference pose and don’t animate. This is controlled by **Project Settings > Verse > Use Skeletal Meshes as Mesh Components**.

New projects have **Use Skeletal Meshes as Mesh Components** enabled by default. Existing projects and published islands are unchanged, but you can opt in by enabling **Use Skeletal Meshes as Mesh Components**. Once enabled, it can’t be turned off.

Projects with Scene Graph Animation already enabled use skeletal meshes as mesh components. To publish them, turn off Scene Graph Animation, then enable **Use Skeletal Meshes as Mesh Components**.

**Action Required**

When **Use Skeletal Meshes as Mesh Components** is enabled, each skeletal mesh is a `mesh_component` class named after the asset (`SK_MySkeletalMesh`), and the asset itself is `SK_MySkeletalMesh_asset`, the same naming used for static meshes. Verse code that uses `SK_MySkeletalMesh` as the asset won’t compile. Opting in doesn’t update existing references, so add `_asset` to the name yourself:

If you miss one, Verse reports this as **Script error 3509**, naming the type `type(SK_MySkeletalMesh, SK_MySkeletalMesh)`.

To learn more, see [Create a Custom Outfit with Canvas](https://dev.epicgames.com/documentation/fortnite/create-a-custom-outfit-with-canvas-in-fortnite).

## Reparenting SceneGraph Components Will Be Blocked

A component belongs to the entity it was created with. Adding a component to a different entity, or moving it from one entity to another, was never officially supported. Currently, the framework does not block it, but in the future, this operation will fail, making the component stay with its owner. Therefore, we suggest that all users refactor their code if they make use of these operations. In 44.00, we will start logging an error for this:

The following Verse operations are affected:

## SceneGraph UI Module Added

There is now a `UI` module in `/Verse.org/SceneGraph` that may require projects developed prior to 44.00 to be updated. Instructions on how to do this are below.This module has no new features at this time.

Action Required

If your project has a module named `UI`, or content in a `UI` folder in your Content Browser, then you’ll need to update the project in order to release on 44.00 or later.

If your code also has `using { /Verse.org/SceneGraph }`, the name `UI` will match both your module and the new one. (Verse reports this as **error 3588: Ambiguous identifier**.)

You don’t need to move or rename your content to fix this. Instead, you can fully qualify references to your project’s `UI` module with its complete path:

The same applies to deeper references (for example, `UI.Widgets.MyWidget` becomes `(/yourname@fortnite.com/YourProject:)UI.Widgets.MyWidget`) and any `using { UI.… }` statements that point at your own module. Search your Verse files for `UI.` to find every spot that needs updating.

## Moving to /Verse.org/SpatialMath

`/UnrealEngine.com/Temporary/SpatialMath` is being deprecated in favor of `/Verse.org/SpatialMath`.

- **In UEFN v44.00:** Epic APIs now accept the new types alongside the old ones, so you can migrate a file at a time. `vector2` and `vector2i` have moved to `/UnrealEngine.com/Temporary/UI`, and the old names still work.
- **In UEFN v45.00:** The old module will be deprecated. Code still compiles and runs, but each use gives a warning. Persisted `vector3` fields can then be retyped, and saved data will convert automatically.

**Known issue:** if a file imports both `/UnrealEngine.com/Temporary/UI` and `/UnrealEngine.com/Temporary/SpatialMath`, calls to `vector2` functions such as `Distance` will give an ambiguity error. To fix it, remove the old SpatialMath import or qualify the call.

To migrate, swap the import and rename X, Y, Z to Forward, Left, Up. Negate Left for positions and directions, but not for scales.

For the full guide, see the [Verse Spatial Math Migration Guide](https://dev.epicgames.com/documentation/fortnite/spatialmath-migration-guide-in-fortnite).

## Map Verse API

You can now control the minimap and full-screen map from Verse. With **map layers**, you can show different maps to different players, and change what those maps look like while the game is running. For example, you could show a closeup of the arena during a boss fight, give each team its own tactical map, or swap in a hand-drawn map for a story section.

Each map layer has:

- **A group:** The players who see the layer. Players join and leave layers through an `agent_group`.
- **A view:** Where the map image comes from and the area it covers:
  
  - `map_capture_source` renders the world live.
  - `map_texture_source` shows a texture.
  - `map_material_source` shows a material.
  - Sets the area with `Center` and `Width`.
- **An appearance:**
  
  - Zoom — A fixed factor, or full frame to fit the whole map.
  - Shape — Square or circular.
  - Rotation — Rotates with the player or stays fixed.
  - Opacity, and an optional separate opacity while the player is moving.
  - Whether the info panel shows on the full-screen map.
  - An optional mask material.
- **A priority:** Decides which layer a player sees.

**How layers resolve:** Layers don’t stack. Each player sees one map — the enabled layer with the highest `Priority` whose group is included. When priorities are equal, the layer that most recently became active for that player wins. Map Controller devices are ranked in the same order, so Verse layers and devices work together. Players who aren’t in any layer see the normal island map.

You can also give one player their own appearance within a shared layer by setting `Appearance` on their member info.

### Verse Example

Map layers are cleared when a round ends, so add them again at the start of each round.

> **NOTE**
> If your project defines anything named `Map`, or has a module or folder named `UI`, the Verse code that imports `/Fortnite.com/UI` may fail to compile because the names clash with the new module. Rename the conflicting definition, module or folder to resolve the error.

### Summary Snapshot

The `/Fortnite.com/UI/Map` module was added for controlling the minimap and full-screen map from Verse.

- `map_layer` is a map shown to the players in an `agent_group`, with `View`, `Appearance` and `Priority` that can be changed at runtime, plus `Enable()`, `Disable()` and `IsActiveFor[]`.
- `(Entity:entity).AddMapLayer`, `RemoveMapLayer` and `GetMapLayers` register and list layers on the simulation entity. Adding and removing return `add_map_layer_error` / `remove_map_layer_error` on failure.
- `map_capture_source`, `map_texture_source` and `map_material_source` set where the map image comes from.
- `map_appearance` sets zoom (`map_zoom_fixed`, `map_zoom_full_frame`), shape (`map_shape`), rotation (`map_rotation_mode`), opacity, walking opacity, the info panel, and a mask material.
- `has_map_member_info` lets you override the appearance for individual players.
- Values that are `NaN` (not a number), infinite, zero or negative where they must be positive are ignored instead of applied.

## Scene Graph Cameras

The Scene Graph camera API is out of Experimental, so you can now publish islands that use it. Build cameras from entities and components, switch between them with camera directors, and shape them with camera modifiers, either in the Details panel or from Verse.

Physical cameras also get ISO, shutter speed, and focus distance settings so you can control exposure and depth of field.

> **NOTE**
> The Camera Far Clipping plane property on camera components has been removed as it wasn’t implemented properly. Your code will need to remove references to this property.

## Camera Modifiers

The Epic-provided camera modifiers are out of Experimental too. This covers Attach To Entity, Boom Arm, Offset, Collision Push, Set Translation, Set Rotation, and the Panning and Dolly Framing modifiers. Stack them to build third person, top down, side-on, and fixed cameras for islands you can publish.

Modifier stacks are also out of Experimental. They are the shared building blocks behind camera modifiers and health and damage modifiers.

A new Field of View modifier (Experimental) allows you to change the camera's field of view during gameplay.

> **NOTE**
> The Dampen Rotation and Dampen Translation modifiers have been removed from this release. You’ll need to remove any references to them. They may come back in a later release.

## Scene Graph Input (Experimental)

Scene Graph input is an experimental feature that lets your entities react to what players press the same way they react to other scene events. Subscribe an entity to a player's input, and its components receive each input in OnReceive. Subscribers get input from the highest priority down, and any of them can consume an input so that lower priorities never see it.

With the API, you can build:

- Pause menus and dialogs that stop your other Verse code from reacting to input while they are open.
- Radial menus and quick slots that take a button from your other Verse code only while they are on screen.
- Gameplay systems that each handle their own controls without stepping on each other
- Four standard priorities — Modal, Menu, HUD, and Game — that keep systems from different developers in a consistent order.

> **NOTE**
> Scene Graph input events are delivered on the server only. Consuming an input hides it from your other Verse code. It doesn't stop Fortnite's own controls, such as jumping or firing, but we are fixing this in a later release. As with all Experimental features, you can't publish islands using this feature yet.

## Health and Damage Pipeline

The health and damage pipeline is out of Experimental, so you can now publish islands that use it.

This release also adds:

- Starting and maximum Overshield, Shield, and Health settings on NPC prefabs, in the Details panel.
- Damage and healing events from Fortnite weapons for your components on the hit entity and its prefab, not just on the entity that holds the health component.

Some APIs changed before the pipeline left Experimental. Here are changes you’ll want to be aware of:

**Health pools:**

- You can no longer set `health_component` pools in the Details panel or in archetypes. Use `GetHealthPools`, `GetHealthPool`, `AddHealthPool`, and `RemoveHealthPool` from code instead.
- Pool values saved on placed entities are not kept.

**Health adjustment participants:**

- Contributors on health_adjustment_context are now called Participants, which matches ability_context. Rename it in your code.

## Loot Pools (Experimental)

Some Loot Pool APIs changed in this release. Here are changes you'll want to be aware of:

**Loot pool contents:**

- `SourceLootPools` on `basic_lootable_component` and Options on `weighted_loot_pool` are now private. Use Add, Remove, and GetAll to change or read them from code.
- Nothing changes in the Details panel.

To learn more, see [Loot Pools API](https://dev.epicgames.com/documentation/fortnite/loot-pools-api).

## Scene Graph Navigation (Experimental)

Navigation is new in v44.00. It gives you an experimental Verse API for finding a walkable path between two world positions for any entity in the scene. Use it to build things like quest guidance, entity movement, chase behavior, route previews, or target selection based on walking distance.

- **Find walkable routes**: Call FindPath with an entity, start position, and destination position to get a navigation_path made of straight path segments. The function returns in the same frame and does not move the entity for you.
- **React to world changes**: Each path is a snapshot that never changes. StaleEvent tells you when something affecting navigation along the path has changed, such as an obstacle being placed across the route, so your Verse code can request a new path.
- **Use paths for your gameplay needs**: FindPath only calculates the route. Your Verse code decides whether to draw it, measure it, use it to compare targets, or move an entity along its segments.

**Notes:**

- This first release focuses on ground-based path finding. It does not yet provide built-in entity movement, alternate body sizes, flying or swimming paths, jumps or other shortcuts, custom area costs, or creator-controlled navigation generation. These capabilities are planned as future additions to the navigation system.
- This is an early Experimental release, and the API is subject to change. You cannot publish islands using this feature.

## Memory Snapshot and Memory Calculation Updates

**Memory Snapshot** adds engine memory to what it reports, and each entry links to the asset behind it. **Memory Calculation** now runs from the editor without a live session. It also adds a spatial view that plots sample points, and, selecting a point, filters the table to it.

## Packed Mesh PCG Node

Packed Mesh collects thousands of static mesh instances from a PCG graph into a single Scene Graph entity, so developers can fill large areas with scenery without creating one entity per mesh.

A PCG node turns a graph's points into one entity with one mesh component. Instances that share a mesh, materials and settings are drawn as one instanced batch and keep their own collision. Developers choose the mesh for each point, set collision and navigation for the instances, and change the result by editing the graph and regenerating. It's for developers filling an island with forests, rocks and ground cover, where spawning static mesh entities creates one entity per point. Instances can't be moved or scripted one at a time, the node runs only in the editor, and the packed mesh loads as a whole rather than streaming with World Partition.

## Conversations Model Update

Conversations is moving to a new language model. This week we introduced gemma-4-26b-npc-v1, a version of Google’s open-weights Gemma 4 26B A4B model that we fine-tuned for NPC dialogue. It replaces Gemini 3.1 Flash-Lite (gemini-3.1-flash-lite), which we will retire from conversations on February 28, 2027. You have until then to update your islands and prompts. You can read our announcement for all the details on the [Fortnite Developer forum](https://forums.unrealengine.com/t/introducing-a-new-language-model-for-conversations-that-reduces-latency-and-makes-npc-dialogue-more-natural/2875206).

*[Video: kaltura V_DGSwgG]*

## Verse Debugger

Alpha support for debugging Verse code is now available directly through Visual Studio Code. You can attach the debugger from VS Code by selecting **Run > Start Debugging** or pressing **F5**. This feature requires an active UEFN session with Use Verse VM enabled in the editor. Available functionality includes:

- Breakpoint verification and hits
- Code execution stepping (step in, over, or out)
- Inspection and visualization of local variables
- Call stack traversal and inspection

## Scene Graph Entity Names

Entity names now follow Verse identifier rules. In preparation for an upcoming release, we’re announcing new restrictions for entity and prefab naming. In the future, you will be able to reference entities and prefabs with Verse by their name. Before this is enabled, we will begin enforcing Verse identifier requirements for new entities and prefabs that are created.

The requirements are:

- Names must begin with a letter or underscore.
- Successive characters must be letters, digits, or underscores.
- Spaces and non-underscore symbols are not supported.

For example, Door_01 is valid; Door 01, 1stDoor, and Door-A are not.

Existing entities with invalid names are not renamed and do keep working. Valid names will become mandatory in a future release, and existing names will be migrated at that point.

See [Expressions - Book of Verse](https://verselang.github.io/book/01_expressions/#identifiers-and-references) for more information.

## Scene Graph Override Icons

Override icons and added icons now appear less often in Scene Graph, so the ones you do see point to changes that matter. Entities you add to your scene no longer display the added icon, and override icons no longer appear in the Outliner for transform components on Prefab root entities. With less noise in the Outliner, it's easier to drill into prefabs and prefab instances and see exactly which fields have been overridden.

## Fortnite Creative Updates

Fortnite Creative 44.00 introduces **Design Mode**, a new way to build your island on PC, console, and mobile, bringing a **new editing interface to Fortnite Creative**. Instead of editing through your character and the Phone Tool, you fly a free camera and work directly on the objects in your island. Point to an object and select it, then move, rotate, and scale it with a gizmo. Surface snapping is on by default, so objects land against floors, walls, and terrain. This release also brings six **ready-to-play** game modes and new ambiances that you can drop on your island with all their devices connected.

Phone Mode is still available and unchanged. If you have already built in Creative, you can start in Phone Mode and a message shows you where to find Design mode. If you have never launched Creative, you start in Design Mode. You can switch between the two at any time from the Menu tab in the sidebar, and Fortnite remembers the mode you last used. Design mode works in Creative sessions on every platform, and in UEFN Live Edit sessions hosted from a PC, which you can join from any platform.

Below are some of what you can do with Design Mode:

- Free Camera to fly anywhere on your island.
- Contextual toolbar for when objects are selected they show actions that apply to it, such as focus, snap to surface, copy, and delete.
- Prefab selection to move or delete whole or single parts of a prefab.
- Quickbar for placing assets one at a time or several in a row.
- Workspace toolbar and Quick Menu to access content, island settings, and the map from one toolbar. The Design Mode quick menu has its own settings for Grid Snap, Rotation Angle Snap, and Building as Prop.
- New game modes and ambiances that are pre-connected devices you can drop in and play. Game modes include Domination, Gun Game, Only Up, and more. Ambiances include Sunset, Spooky, Snowy, Rain, Night, and more.

To learn more about this new mode, see [Design Mode](https://dev.epicgames.com/documentation/fortnite/design-mode).

## Content Browser and Inventory Updates

Check out all the new devices and items available this release!

### New Prefabs and Galleries

- Prefab or Gallery
  
  - Freaky Fields Floor Gallery
  - Freaky Fields Wall Gallery
  - Freaky Fields Roof Gallery
  - Freaky Fields Prop Gallery
  - Freaky Fields Barn
  - Freaky Fields Fields
  - Freaky Fields House

## Roadmap Updates

A few roadmap cards have moved from Q4 2026 to Q1 2027:

- Vehicle Template
- Ratings-Based Matchmaking
- Redirectors
- Late Join
- Single Body Sim
- Developer analytics (renamed Verse Custom Telemetry)

At the same time, we've added a good amount of new work that has either shipped or is shipping soon. In 44.00, that includes Unreal Canvas, Unreal Assistant, Custom Player Characters, and the Map Verse API, among many others.

For the latest on what's in development for Unreal Editor for Fortnite, see the [UEFN public roadmap](https://dev.epicgames.com/community/fortnite/roadmap).

> **INFO**
> Roadmap items are subject to change.

## Navigate Fortnite Documentation with the Reorganized Table of Contents

The Fortnite documentation table of contents now has fewer top-level pages, with the remaining top-level pages now following the order in which a lot of people work: getting started, learning the editor, publishing and monetizing, building gameplay, using editor features, and API reference. Related pages are grouped together, and some top-level pages have been renamed to be clearer about what they cover. This is a phased approach with more changes coming in the coming months to improve navigation through our documentation resources.

Changes this release include:

- Fewer top-level pages with grouped related pages moved under existing top-level pages so content stays together.
- New section for Monetize and Grow that collects content about promoting your island, advertising campaigns, and in-island transactions.
- Improved developer flow with order that supports onboarding first, then everyday use of the editor.
- Clearer naming of top-level categories, with Editor Best Practices becoming Editor Fundamentals, Mobile Development is now Build for Mobile Games, and so on.

Take a look and give us feedback on the [Fortnite Developer Forums](https://forums.unrealengine.com/tags/c/general/feedback-requests-fortnite/254/fortnite/11425).

## Share Your Feedback

Have a feature you'd like to see, or feedback on an existing one? Submit it in [Feedback & Requests](https://forums.unrealengine.com/tags/c/general/feedback-requests/50/fortnite/11425) on the Epic Developer Community forums. For bugs, use [Issues and Bug Reporting](https://forums.unrealengine.com/tags/c/general/issues-and-bug-reporting/172/fortnite/11425).

## Community Bug Fixes

The following fixes are from issues that you submitted to us on the forums. Thank you for your patience, and for reporting these issues!

- Fixed an issue that caused UEFN to become unresponsive while recompiling shaders after a material change.
  
  - [Forum Post](https://forums.unrealengine.com/t/major-shader-compilation-performance-issues/2838182)
- Fixed an issue that caused wildlife to lose their aggression in published sessions, preventing them from attacking players.
  
  - [Forum Post](https://forums.unrealengine.com/t/wildlife-spawners-no-longer-have-aggression/2694712)
- Fixed an issue that caused transform and angle grid increments to reset to a different value when UEFN was restarted.
  
  - [Forum Post](https://forums.unrealengine.com/t/grid-increments-change-on-uefn-restart/2737859)
- Fixed an issue that caused entities attached to a vehicle entity to disappear when re-parented, or to stutter and vanish as the vehicle drove away when attached via `entity_origin`.
  
  - [Forum Post](https://forums.unrealengine.com/t/major-entities-attached-to-a-vehicle-entity-replicate-incorrectly-re-parented-entities-disappear-origin-attached-entities-stutter-and-vanish-with-distance/2739533)
- Fixed an issue that caused a player’s inventory items to be removed when the player was eliminated while using the Infinity Blade.
  
  - [Forum Post](https://forums.unrealengine.com/t/infinity-blade-removes-items-from-player-inventory/1963408)
- Fixed an issue that caused inventory and item component removal events to fire before the removal completed, returning stale results to scene queries.
  
  - [Forum Post](https://forums.unrealengine.com/t/itemization-removing-items-from-inventories-still-leads-to-wrong-unexpected-behaviors/2729797)
- Fixed an issue that caused Debug Input keybinds to take priority over normal keybinds in experiences where debug commands were unavailable.
  
  - [Forum Post](https://forums.unrealengine.com/t/debug-commands-block-building-input-in-all-building-enabled-experiences/2723292)
- Fixed an issue that prevented the FloatToUInt and UIntToFloat material expressions from appearing or validating in UEFN.
  
  - [Forum Post](https://forums.unrealengine.com/t/floattouint-and-uinttofloat-material-expressions-are-invalid-in-uefn-despite-being-mentioned-in-patch-notes/2763841)
- Fixed an issue where setting the rotation of a player character’s entity with SetGlobalTransform moved the player but didn’t turn their view.
  
  - [Forum Post](https://forums.unrealengine.com/t/every-player-teleport-method-has-a-different-problem-invisible-players-relocating-screens-and-broken-rotation/2838067)
  - Fixed an issue that prevented picking a material, mesh or texture for a component when the entity’s name contained a space.
    
    - [Forum Post](https://forums.unrealengine.com/t/when-you-add-a-new-entity-to-a-prefab-and-change-the-name-before-doing-anything-else-materials-will-not-be-accepted/2690281)

For the full list of fixes scheduled for 44.00, see this search on the [Epic Developer Community Forums](https://forums.unrealengine.com/search?q=%27Closed%27%20as%20%27Fixed%27.%20The%20issue%20will%20be%20addressed%20in%2044.00%20order%3Avotes)

## Fortnite Ecosystem Updates and Fixes

### Creative

**Fixes:**

- Fixed an issue where launching the game through a direct link landed players on their last played island instead of the linked one.
- Fixed an issue where spectators of scheduled tournament matches received a match but failed to join.

#### Gameplay

**Fixes:**

- A Newton physics pawn no longer gets stuck while sliding and falling due to network de-syncs.
- Fixed an issue where the Infinity Blade was not affected by the Eliminated Player's Items island setting.
- Sets the weapon owner `state const` `object `on an item entry when running with authority after scoped third-person targeting mode is turned Off. This stops clients from changing the replicated item entry state locally.

#### Items

**Fixes:**

- Fixed an issue where the weapon quick bar stayed visible after the weapon fort_inventory was removed from a player. This happened only when the quick bar held no items. The quick bar now hides in both cases.

#### UI

**Fixes:**

- [Slate]: Applied a fix for ListView pixel-scroll overshoot when scrolling into view mid-glide. ScrollIntoView's proximate-entry pixel-scroll path measures the delta from the painted offset but applies it through ScrollBy, which accumulates from the desired offset using an average item rate. With a glide already in flight and using mixed-height rows, that double-counts the in-flight motion and overshoots, so the widget being scrolled into view can land off screen instead of on it.
- [Slate]: Added `ScrollByPaintedPixelDelta`, which walks real row sizes from the painted offset to land pixel-exact, falling back to ScrollBy when the walk can't resolve (for example, rows not yet generated). Used by the `SListView `proximate-entry alignment path and `CommonListView `cross-entry reveal path; both are gated behind `Slate.ListView.UseNestedRevealCorrectness.` Also factored the shared Would this delta cross a list boundary check (used by the `ScrollIntoView `exact walk and by `ScrollByPaintedPixelDelta`) into a single helper, `IsPixelScrollAtListBoundary`.
- [Discover]: Fixed an issue where, if a user pressed down quickly on a controller through two stacked video rows, they could end up with the newly-focused card scrolled out of view.

### Creative and UEFN

**New:**

- Each wave player node in a SoundCue graph notifies its owning cue when its SoundWave loads and resolves, and updates the SoundCue Duration and PlayWhenSilent values.

**Fixes:**

- Fixed an issue where the lobby privacy setting for moderators could show Public even though moderator sessions are always private. The privacy option is now locked to Private for moderators.
- [Creative] Fixed an issue where players could still join a party member's in-progress session on islands with the Social Joining setting disabled.
- Fixed an issue where the Creative Options menu section appeared for players in public matchmade island sessions.
- Fixed an issue with linked multi-select queued and duplicated actors that no behavior accepted.
- Fixed invisible walls on prefabs with floors that have a FortPhysicsComponent.
- Fixed an issue where clients would timeout waiting to respawn after ending the game in a UEFN session.
- Fixed an issue where the scale jumped when Grid Snap was toggled off during a press.
- Fixed an issue where the grid snap guide did not follow the asset during a scale.

#### Devices

**New:**

- CreativeDeviceTools: Lets object tools set a creative_prop_asset @editable from a prop Blueprint or playset prop item path.
- CreativeDeviceTools: Retired the PlaceDevice and added LevelToolset.AddToSceneFromAsset to use in its place.
- CreativeDeviceTools: Retired ListDeviceProperties, GetDeviceProperties and SetDeviceProperty for the generic object tools.
- CreativeDeviceTools: Let RemoveEventBinding remove a binding where the source device was deleted.
- CreativeDeviceTools: Made the device operations private to the module.
- CreativeDeviceSubsystem: Filters ListClassicDeviceOptions by option name and category.
- CreativeDeviceTools: Retired AuthoredNamePropertyAccess. Now device property tools go through UToolsetLibrary.
- CreativeDeviceTools: Converted Verse references to placed devices and props through the toolset library.
- CreativeDeviceTools: Dropped the PythonScriptPlugin dependency.
- CreativeDeviceTools: Always registers UCreativeDeviceSubsystem's tools and deletes DeviceToolset, which it replaces.
- CreativeDeviceTools: Added the UCreativeDeviceSubsystem, the subsystem that will replace DeviceToolset. It is registered with the AI toolset registry only when in CreativeDeviceTools.
- DeviceToolset: Dropped the Character Template visibility check.

**Fixes:**

- CreativeDeviceTools: Now refuses Verse device setting values outside their declared bounds in SetDeviceProperty.
- CreativeDeviceTools: ListDeviceAssets no longer forces a synchronous asset registry search.
- CreativeDeviceTools: Stopped the Verse device reference converter from crashing on a property that has no owner

#### New Features

**New:**

- [InputToolset]: Made ApplyInput findable because AI agents could not find the tool for player input when its description did not name the task. This lets it target a PIE world and report what the game did. These changes include:

- An updated InputToolset description so agents pick it to press or hold keys for the player in PIE or standalone.
- Updated SlateInspectorToolset PressKey and KeyDown docs to point to InputToolset.ApplyInput for player input.
- Updated ApplyInput and IsInputApplied to take one request struct each, with an optional world to drive a chosen PIE client.
- Added a result to ApplyInput: the world and PIE instance that got the input and, per entry, held ticks, the ticks on which a game input handler ran, what a key maps to, and whether a handler is bound.
- Updated IsInputApplied to return the world it queried and one state per entry, instead of a list of Booleans.
- Fixed handlers that run on release not being counted: the hold now completes one tick after release.
- Added a refusal of entries another hold on the same player still holds, and of entries repeated in one call, since two holds of one key or action cut each other short.
- Updated holds to wait through PIE paused from the editor, a world that stops ticking, a debugger break or a long hitch, and to go on once play resumes: DurationSeconds counts the time the target world plays.
- Added Python support for both tools and their structs.

### Platform

**New:**

- [Asset Registry] Cooked asset registries now store localized text tag values in a single blob, which reduces memory.
- Added a new editor tool for audio property sheets, with better visualization.

**Fix:**

- Fixed an issue where the Use button briefly showed its default icon while it faded out on mobile, and was reported as the secondary ability button appearing.

#### Windows

**New:**

- Improved the crash dialog to render text more clearly on high DPI displays.
- Optimized resource tracking to reduce CPU usage for DX12 on Windows.
- Allowed the Rendering Mode option in video settings to change without requiring the game to restart.
- Added a keyboard bind converter from QWERTY to active keyboard layout.

### Scene Graph

**New: **

- Added an experimental guard template.
- Added an island setting for the pawn entity origin, Ground (for new islands) or Center (for existing islands).
- SceneGraph: Now avoids reinitializing preview entities while dragging them in order to improve performance dragging in large prefabs.
- SceneGraph: Now avoids reinitializing entities while dragging the gizmo in order to improve performance when transforming large prefabs.

**Fix: **

- Fixed an issue with determinism of entity prefab concreteness.

#### Cameras

**New: **

- Modifiers added to a camera director's own Camera Modifiers don't change the cameras it shows. Uses its Post Camera Modifiers or Presentation Camera Modifiers instead.
- There is now a class that subclasses camera_modifier that can't override Evaluate yet. To write your own modifier, implement a modifier(camera_state) instead.
- While a Scene Graph camera is active, player facing and interaction distances still follow the Fortnite camera. As a workaround, add a Third Person Controls or Side Scroller Controls device to your island.
- The Dampen Rotation and Dampen Translation modifiers aren't available in this release while we fix them. Remove any references to them from your code.

**Fixes: **

- Fixed an issue where a camera director shown by another director showed the world origin when it had no cameras. It now views the world from its own entity.
- Cameras: Fixed an issue where a client briefly showed the view from the world origin while waiting for a camera modifier that runs on the server.
- Cameras: Fixed an issue where the result of a custom camera modifier never reached the client.
- Camera clipping planes: NearClippingPlaneDistance is now optional. Set it with option{Value}, or leave it unset to use the default. FarClippingPlaneDistance is no longer available in Verse until we re-adress its implementation.

#### Health and Damage

**New: **

- On wildlife templates, AddHealthPool and RemoveHealthPool have no effect, and the Shield pool doesn't absorb damage.
- The Fortnite health component only works on NPC templates. Fortnite vehicles and building props don't use the pipeline yet.
- Some weapons don't damage entities, including the Flare Gun, Pumpkin Launcher, and Ripsaw Launcher. Fortnite healing items such as the Slurp Bazooka can't heal entities.
- Fire, gas, and other lingering damage hits an entity once when it enters, and doesn't keep damaging it while it stays inside.

#### Input

**New: **

- Consuming an input event doesn't stop Fortnite's own controls. The character still jumps, fires or moves.
- Checking an input event's action against your own input action with = can fail even when they match.
- If an action is active only through Fortnite's own controls, Scene Graph subscribers receive nothing for it, or only the phases your GetInputEvents subscriptions listen to. Turn on a mapping that contains the action with AddMapping.
- The Left value of Move is positive when the player moves right.
- On mobile, listening to WeaponPrimary from Verse can now hide the on-screen build button.

**Fixes: **

- Fixed an issue where a Verse-only push changes crashed the session when the project's Verse code used input.
- Fixed an issue where a lost network packet could drop a player's input. The server also now applies each input on the frame the player acted on it.
- Fixed an issue where AvailableInputDevices reported a keyboard and mouse on consoles and mobile devices even when none was connected.

#### Interactions

**Fixes:**

- Fixed an issue where players could use an interactable_component or basic_interactable_component from farther away than the distance where its prompt appears.
- Fixed an issue where an interactable_component that was disabled before the game started could never be enabled again.
- Fixed an issue where players could not interact with an entity whose interactable_component was added at runtime, after its mesh already existed.

#### Loot Pools

**New: **

- SourceLootPools on basic_lootable_component and Options on weighted_loot_pool are now private. Use Add, Remove, and GetAll to change or read them from code. Nothing changes in the Details panel.

### UEFN

**New:**

- JsonUtilities: Advertises maxLength and Verse string properties in generated JSON schemas.
- The thumbnail for a project can now be set through the project settings.
- The HTTP flush was optimized when shutting down a project.

**Fixes:**

- ToolsetRegistry: Fixed an issue where SetObjectProperties refuses a value outside of a property's declared bounds.
- [PCG] Fixed an issue where static mesh entities spawned with PCG were not showing in-game when there was no other entity in the world.
- Fixed several cases where config files were re-ordering arrays. This was most often seen with Grid Snap.

#### Animation and Cinematics

**New:**

- [RigMapper] Definitions can now be created, saved, and deleted under any project content root. The scripting tools now respect asset permissions.
- [RigMapper] Made the Rig Mapper editor tools (assets, definitions, graph editing) callable by AI assistants.
- [RigMapper] Added a Pose Pairs tab for capturing, reviewing, and committing pose-pair mappings from live Face Boards. The post-process Anim Blueprint and Pose Asset of the skeletal mesh are selected automatically.
- [RigMapper] Added CrossRig mapping, which proposes a mapping between two face rigs automatically and lets you refine it interactively.
- Skeletal meshes now support polygons. This includes importing polygons from FBX, exporting polygons back to FBX, displaying polygon wireframe outlines in the skeletal mesh editor, and honoring polygon topology with selection and editing in the skeletal mesh modeling tools.
- [RigMapper] Added an Import Curves from Skeletal Mesh picker for bringing curves into a definition.
- [RigMapper] Added a preview panel to the Rig Mapper definition editor, with an animation picker and an input curve selector.

**Fixes:**

- Updated `HandleGetSelectedClicked` and `HandleBrowseClicked` so they can deal with pin custom widget types for expected rig element types. Also added OnGetSelectedClicked and OnBrowseClicked support for curve pin widgets

#### Audio

**New:**

- `-DeterministicAudio` command line flag now gives a repeatable audible offline render. The new `-NonRealtimeAudio` command line flag keeps the old behavior that was rendered offline but had unpredictable playback latency.
- Added Subtitle Sections in the Sequencer that start and stop when the section ends. Previously, they would continuously re-queue in short bursts.

**Fixes:**

- [AudioModulation] fixed use-after-free in `UMovieSceneAudioControlBusMixSystem::ClearBusMixes`.
- [Subtitles] SoundWaves now respects components Suppress Subtitles property.

#### Editor

**New:**

- Added a new MCP toolset for Memory Calculation and Map Memory.
- Memory snapshot now reports texture/mesh streaming, RHI and video memory, device, display, quality, world streaming and player count as trace metrics.
- [Verse] Added allowable @editable maps.
- Optimized editor shutdown time with the VerseMessageServer.
- Optimized closing project and unloading packages. Now sits at approximately one second per 10,000 packages unloaded by reducing the number of updates.
- Optimize editor shutdown for Fab.
- [Memory Snapshot] Added the ability to jump directly to an asset.
- [Python] Added edit_property / modify_property to Unreal objects and structs, and edit_value / modify_value to unreal.InstancedStruct, using the same mechanism as the container edit / modify. Optional properties now return a copy of their value.
- Improved and stabilized support for baking primvars into textures when importing static meshes from USD.
- Added support for importing USD skeletal meshes with blend shape inbetweens at weights outside the [0, 1] range.
- Python: Added edit, modify and edit_each to Unreal containers to allow in-place editing of container elements.
- Added skeletal mesh support to the LodSubtreeAPI schema handler for USD imports via Interchange.
- Added the Automatic Texture Size option to the export options dialog that is shown whenever materials are exported to USD, which automatically picks the material bake texture size based on the textures used by each material.
- Blueprint types can now be used by Python.
- Spawns groom components on level import when importing USD files via Interchange.
- Fixed off-by-one issues on when exporting and importing geometry caches to and from USD. Added the Skip Constant Values advanced geometry cache export option to control whether to write out to USD attribute time samples that don't change every frame.
- Added Edit Selection in Property Matrix to the Audit Assets browser's context menu.
- [Interchange] Added the ability to Import as a Prefab.
- [Interchange - glTF] Now restricts URI to be under the glTF file base folder, failing import on out-of-folder URIs.

**Fixes:**

- Fixed some performance issues when importing and baking USD files with lots of point instancer instances.
- [Spatial Profiler] Map Memory Budget and its per-type sub-metrics now default the Cell Method to Max when the user has not picked one.
- Fixed an issue in the project browser that could make the last opened project not show in the project list.
- Fixed a crash when force-deleting assets from a commandlet with EntityFramework loaded.
- Improved validation of paths in writable folder permission checks.
- Applied a fix for when using undo in the prefab editor and instanced sub-objects using construction scripts could have their defaults lost.
- [Python] Iterating an unreal.Set or unreal.Map (including its keys, values and items views, and edit_each) now raises a RuntimeError if it changes size during iteration, matching the behavior of a Python set or dict.
- [Python] Setting a property on a temporary copy of a struct container element (eg, `foo[0].bar = x`) or of the value of an optional property (eg, `obj.get_editor_property(Foo).bar = x`) now raises a RuntimeError, rather than silently changing a copy that is immediately discarded.
- [Python] Numeric conversions now raise OverflowError for values outside of the range of the type being converted to (rather than truncating them).
- Fixed a crash when undoing a Niagara scratch pad script rename and reusing the name.
- Fixed an incorrect triangle material slot assignment when exporting to USD static meshes that were originally imported as quads.
- [Interchange] Fixed empty FBX SM import regression.
- Fixed a crash when saving a geometry cache asset imported from USD while it was being rendered in n Save import mode.
- Fixed issues when importing from USD groom would cache with end control points.
- Fixed the USD Interchange geometry cache level import that applied some hierarchy transforms twice.
- Fixed assets disappearing after files changed on disk in the installed folder.
- Fixed the editor not saving its window layout when closed through File > Exit.
- Fixed migrated assets staying hidden until the Editor was restarted.

#### Editor UI

**New:**

- [Override badges] A collapsed row shows the nested badge for any instance below it, including under plain entities.
- [WidgetFinder] Query and WaitForQuery return requested fields instead of a fixed set. The request gains Fields (default: type, name, x, y, abswidth, absheight, visible, detached), and each match is a Ref plus a Fields map holding exactly the requested values as typed JSON. Agents reported missing values (text, brush names, checked) and responses dominated by path (1-2 KB per match), which is now opt-in. Unknown fields fail the call before the query is parsed, in both Query and WaitForQuery. The error lists every unknown name and every valid field, so the request can be fixed without calling GetQuerySyntax.
- Added Edit Selection in Property Matrix in the level editor actor context menu when a single actor is selected, matching the Details panel button.
- Prefab instance badges: Moving a root will no longer show the override icon. Moving or rotating a prefab instance is how you place it, so the root's transform no longer lights the override badge on the entity, on its transform component or in the outliner tooltip. Scaling still does.
- Override UI (outliner badge, component tree badge in Details) is now only shown for entities instanced from a prefab: members of a placed instance in the level, and prefabs deriving from another prefab in the prefab editor.

**Fixes:**

- Double-clicking a .verse file in Revision Control > View Changes now opens it in the user's Verse Editor.

#### SlateInspectorToolset

**New:**

- SlateInspectorToolset now uses the WidgetHelper ref cache and its own FSlateInspectorToolsetRefCache is removed.
- FSlateInspectorToolsetSnapshotRenderer::Render no longer takes bResetCache; the cache is shared, so a snapshot must not invalidate refs other tools handed out.

#### WidgetFinder

- `FWidgetFinderQueryMatch::Ref` is now an FName.
- [Details Panel pickers] Renamed the Instance view to Create and added tooltips for the Reference and Create views.
- [WidgetFinder] Enabled the plugin and toolset in UEFN for creators (shipping editor, AllToolsets, tab allowlist). Access it using Window > Developer Tools > Debug.
- Added FSlateCoreDelegates so WidgetFinder no longer needs Slate debugging since it only needs a few delegates. No need to include all dependencies and extra cost just for those.
- The Details panel now shows entity names in the subobject tree.
- [Outliner] Added a new Show Entity Suffix option, when disabled entity GUID suffixes are hidden from the Outliner.
- Updated the Scene Graph component icon.
- Moved Find in Blueprints, Find in Materials and Find in Niagara into a single Find group in the Tools menu.
- Added Expand All / Collapse All to the TEDS entity reference picker.
- [WidgetFinder] Added WidgetFinder as an experimental tool that mirrors the running widget tree into the storage backend of your choice and offers an advanced query syntax to retrieve its data.
  
  - The in-memory database lives during the game/editor session and is discarded at the end, it is built once and kept up to date incrementally using various slate debugging events to be efficient and lightweight.
  - The search term registry holds all query-usable terms, uses data-driven validators+rules to auto-generate its own documentation for users and agents, and new search terms can be added easily.
  - Widget extractors allow retrieval of data from specific widget types to store them in the store, they can then be queried using a registered syntax term.
  - The already built-in functional query terms cover search by value, meta, aggregate, combinator, relationship, and selector.
  - The query parameters supported are bool, integer, string, (sub)query, path (allows to identify a unique widget).
  - This tool can be used in a cooked build along its panel UI since it is made of runtime slate widgets. Use the command to access it everywhere.
  - The UI panel shows a listview of widgets matching the active query and a detailed view for the selected row. You can swap between horizontal/vertical view and swap the storage backend in-use if multiple choices are available (each backend defines a priority, higher wins and is selected by default), you can also access the auto-generated documentation tab to have a summary of all search terms registered with their description and when new terms are registered they will appear there as well.
  - Once a row is selected, its widget is highlighted in the view (same as WidgetReflector). The service allows to register observers that resolve once a query matches (more efficient than constant store polling). They will be used by agents for async wait tasks.
  - Use WidgetFinder.Open command to display the window panel and WidgetFinder.Start command to enable service (disabled by default), you can also go into Tools/Debug/WidgetFinder in the editor to open tab and use the start button in the panel to enable the service, then start typing a query to find widgets.
- [WidgetFinder] Added an agent toolset that reuses the same background service as the main panel:
  
  - Agent can start/stop service or check its status, it can retrieve the query syntax that is auto-generated from the search terms registry (when new terms gets added, they will appear too unlike a static comment).
  - It can perform queries to retrieve widgets using pagination or highlight them in the view to confirm query, it can also wait async for a query to resolve (instead of constant polling, this will use a store observer with a callback when a match is found) with various options (timeout, comparison threshold).
  - When a function call fails, an error message is provided with the reason, when it succeeds the total match count along the widget's data is returned (the Ref provided allows it to act on the widget directly using SlateInspector allowing for automation sequences like Locate+Act).
- [WidgetFinder] Added agent toolset that reuses the same background service as the main panel:
  
  - An agent can start/stop service or check its status, it can retrieve the query syntax that is auto-generated from the search terms registry. When new terms get added, they will appear too unlike a static comment), it can perform queries to retrieve widgets using pagination or highlight them in the view to confirm a query, it can also wait async for a query to resolve (instead of constant polling.
  - This will use a store observer with a callback when a match is found with various options (timeout, comparison threshold).
  - When a function call fails, an error message is provided with the reason, when it succeeds the total match count along the widget's data is returned (the Ref provided allows it to act on the widget directly using SlateInspector allowing for automation sequences like Locate+Act).
- [Data Table] Allow columns to be hidden via the Header selection menu and allow drag-to-scroll
- [EditorUsability] Slate Changes required for slate automation tool to improve widget metadata extraction and identification.
- Added missing getters to retrieve widget attribute data, setter is present but getter is not.
- Added missing GetResources in widget style type to allow brushes to be searchable.
- Added ParentClassData in slate widget class descriptor to walk class hierarchy at runtime.

**Fixes:**

- WidgetFinderToolset now mints its query refs in the WidgetHelper ref cache and no longer depends on the SlateInspectorToolset module.
- [Editor] Fixed docked tab-order shuffling.
- On Windows, a tooltip held at the shared edge of two monitors with different DPI scaling no longer flickers between the two sizes. This happened when the cursor was on the lower-DPI monitor and the higher-DPI monitor was to its right or below.
- Fixed an issue where the Details panel Edit Selection in Property Matrix button did nothing if not opened before that session.
- [SlateInspectorToolset] Fixed Snapshot sees inside graph editors and reports sizes in pixels like positions.
- Now shows the Doodle section in Editor Preferences with only its Colors setting.
- [Doodle] Improved share target compatibility checks. Save to asset share targets now check whether the asset class is allowed. Doodle sequencer checks whether the custom binding class is allowed.
- Fixed a selection/camera jump when chaining Shift-drags on the new TRS gizmo.
- [WidgetHelper] Fixed an issue where the Widget reference never changed during a session.
- Made constructor private and ref cache non-copyable to only allow a single instance.
- Reset removed to avoid clearing the ref cache. This was causing the same identifier to be reused on other widgets.
- [WidgetFinder] Fixed a crash in FCache::HandleWidgetInvalidated during mid-slot construction, enqueues pending children to process them later now.
- [Color Picker] Fixed the color wheel selector jumping to the rim when clicked.
- [Color Picker] Color wheel now hides the cursor as soon as the mouse is captured rather than on first drag movement, avoiding a visual mismatch in high-precision mode.
- [Color Picker] Escape now cancels windowed color pickers (modal, non-modal or creation override).
- [Color Picker] Now focuses the R spin box on open, and fixes the tabbing behavior.
- Fixed Find in Materials menu showing up in every window.
- Fixed search keyword highlighting in Prefab Editor outliner.

#### Environments and Landscapes

**New:**

- WaterBodyIsland now allows terrain properties.

**Fixes:**

- Fixed a potential crash following an undo action to a landscape.
- Fixed a semi-random crash when loading an old landscape (one without edit layers).
- Fixed a crash that occurred when fallback grass-name fixup collided with an existing grass name entry. This situation now leads to a warning log as well as a Map Check warning with an action to let the user force-rebuild landscape grass data, which fixes up all such ambiguity (and dirties all landscape proxies, which also helps as this problem only occurs when loading data from a previous engine version).
- Fixed landscape shortcut keys (comma, period, escape) being detected when editing a text box.
- Fixed shader warnings when entering landscape paint mode.

#### In-Game UI

**Fixes:**

- Fixed an issue where a widget's view bindings stopped working in-game if a binding's conversion function had a split struct pin (for example, Make Transform with Translation split into X and Y). The widget compiled without errors, but in-game, the split binding and every other binding on that widget stopped updating. When the widget was loaded, the Output Log showed that the conversion function has an orphaned pin.
- [Verse UI] Fixed a name collision that caused SetFocus to fail to resolve the correct widget in a panel of same-class widgets.

#### Materials

**New:**

- Enabled the new Material Translator in UEFN. This uses a new engine system to convert material graphs into shader code. For this release, your existing materials should look and behave the same as before, with new user-facing material features coming in future releases.
- Added resident texture dimensions option to TextureProperty material expression.
- Material function descriptions now support localization.
- Added a Buffer Visualization menu to Material Editor viewport.
- [MaterialEditingLibrary] Added `get_input_node_output_names_for_material_expression`, which returns the source output name for every input pin of a node. The previous call only reported the first pin wired to a given source. This also fixed an issue where connecting by output name used stale stored outputs, so a renamed Dynamic Parameter output failed to connect until something listed the outputs. Connections now use the current output list. The channel letters R, G, B and A no longer select a Dynamic Parameter’s first four outputs, so use the names `get_material_expression_output_names` returns instead.
- [MaterialEditingLibrary] Added `get_material_root_node_position` and `set_material_root_node_position` to read and move a material’s output node from Python, because that node’s position wasn’t exposed to scripts. Setting the position marks the material’s package dirty so the change is saved. If the material is open in the Material Editor, the node moves there right away and applying the editor’s changes won’t move it back.

- [MaterialEditingLibrary] Added six Python functions to `MaterialEditingLibrary` for named reroutes, because scripts could place Named Reroute Declaration and Usage nodes but couldn’t bind a usage to a declaration, so every usage made from script failed to compile. You can now create, rename and recolor declarations with `create_named_reroute_declaration` and `update_named_reroute_declaration` without recompiling the material. You can also create and bind usages with `create_named_reroute_usage` and `set_named_reroute_declaration`, and read the link in either direction with `get_named_reroute_declaration` and `get_named_reroute_usages`.

**Fixes:**

- Fixed an issue when a material’s shaders fail to compile. The engine stored the shader errors but no matching entry in the list of nodes caused each error, so the two lists stopped lining up. Mesh merge, which HLOD builds use, later analyzed the same material, added an error of its own, and tripped an Ensure that checked that the lists line up. Now, we give each shader compiler error an empty node entry, the same way that the translator records errors that don’t come from a node.

- [MaterialEditingLibrary] Fixed an issue where duplicating a material function input or output with `duplicate_material_expression` copied the pin’s internal ID, so callers rewired the copy’s connections to the original pin the next time the function updated. Duplicated pins now get a new ID, the same way that pins create or paste in the Material Editor. Scripts that duplicated a pin and then deleted the original no longer keep callers wired to the copy, so you will need to edit the pin in place instead.

- [MaterialEditorTests] Merged the Material Editor Python tests from sixteen files into one, because each file carried its own copy of the same scratch-folder setup, error-check helper and registration boilerplate, and several of those copies had drifted apart. Duplicate tests were removed, weak checks were strengthened, and a new test confirms that moving a material’s output node from a script also moves it in an open Material Editor. Only deleting all nodes and creating a named reroute declaration runs against both a Material and a Material Function. Material-only tests keep their `_Material` names, so existing test filters still select them.

- [MaterialEditingLibrary] Fixed an issue where `delete_all_material_expressions` and `delete_all_material_expressions_in_function` skipped nodes because they deleted from the same node list they were looping over, so some nodes survived a single call. Both functions now delete from a copy of the list, so one call removes every node, and each node is still unlinked and disconnected from the material’s inputs as before.

- [MaterialEditingLibrary] Fixed an issue where `recompile_material`, `get_material_error_expressions,` and `get_statistics` returned empty results when the editor had no renderer, such as when it was started with `-nullrhi` or as a commandlet without `-AllowCommandletRendering`. This caused  a broken material that looked like one that compiled cleanly. These calls now raise a script error that explains the editor has no renderer and how to get one. Behavior is unchanged when a renderer is available.

- [Material Editor] Fixed an issue where locking or unlocking a material comment box from a script didn’t update an open Material Editor, which kept showing the old lock state until the graph was rebuilt. Script changes to a comment’s lock now update the editor right away, the same as its color, font size and other settings, so the lock icon, resize handle, and title reflect the new state.

- [Material Editor scripting] Fixed an issue where the script call that listed a comment box’s contents left out any comment boxes nested inside it, and a script that moved a section left its inner boxes behind while their nodes moved. The call now also returns comment boxes that sit fully inside the box, using the same fit test it uses for nodes, which matches how dragging a box works in the Material Editor.

- [Material Editor] Fixed an issue where setting a node’s note from a script updated only the text, so the note opened as a hidden comment bubble that appeared only on hover. Setting a note from a script now shows the bubble and clearing it hides the bubble, the same as typing a note in the Material Editor. This setting is saved with the node, and updates an open editor right away.

- [Dynamic Parameter] Fixed an assert that fired when a Python script set a Dynamic Parameter’s `param_names` to a list with fewer than four names. The editor would later read all four names and go past the end of the list. `ParamNames` is now always kept at exactly four entries: missing or empty names become `Param1` through `Param4` and extras are dropped. Reading output names now checks the list’s bounds, so a list resized from Python can no longer cause the assert.

- Fixed an issue where `get_statistics` returned zero instruction counts for a material that failed to compile. Scripts that used those counts to check whether a material compiled would let a broken material through. `get_statistics` now raises a script error that names the material and lists its compile errors, and materials that compile are measured as before. It doesn’t recompile the material, so call `recompile_material` after editing the graph.
- Fixed an issue where Python scripts couldn’t read or set a material function’s `description` after descriptions became localizable, because the field was renamed and only reachable as `description_text`. `description` works again with `get_editor_property` and `set_editor_property` and accepts a plain Python string. `description_text` still works but is deprecated and logs a warning.

- Material instances setting Parent through the property system (Python set_editor_property, generic details views) now re-parents like SetParentEditorOnly, and refuses a cyclic parent instead of hanging the editor.

- Improved MapCheck warning when cooked materials were applied to objects in the scene but lacked the usage flags those objects require. The old warning was misleading and also included a Fix button that could not fix the issue.
- [Material Instance Thumbnail Renderer] Skipped the static-mesh override child when the base was a special engine material that already had the usage. Now removes the one-time 30–75s shader compilation delay in the editor.
- Verse materials and decals now keep the material's alpha when a Verse color is written instead of setting the Alpha value to a default 1 for content uploaded at 44.00 or later.
- [Material Editing Library] Connect/disconnect is now controlled by an input's full property name as well as its shortened pin name, and lists single-input pins as Input instead of None.

- Python API for material function calls now find functions in the palette library, reads a function's pins, and places a call with its pins already made.
- MID auto-instancing and elision, only create FMaterialInstanceResource when a parameter changes from its parent. This will prevent the creation of extra proxy materials allowing more meshes to be instanced during the drawing.

- [Material output node]  Inline constant changes are now undoable
- Fixed material graph output node's input pins' inline constant which creates an undo entry even when no change occurred.

#### Modeling

**New:**

- [GeometryScript] Bulk read access to the normal / tangent overlays (element values + per-corner element IDs).
- [GeometryScript] Mesh inspection / health queries, similar to Modeling Mode Inspect tool
- Remesh tool and geometry script methods now use improved degenerate triangle handling by default.
- [GeometryScript] Added new methods for attaching and managing custom per-vertex and per-triangle data on dynamic meshes.
- [GeometryScript] Added missing functions for manipulating some dynamic mesh attribute layers. Polygroup layers get Delete and Rename. Generic attributes get Create/Query/Delete/Rename.
- [GeometryScript] Exposed implicit (Laplacian/biharmonic) mesh smoothing with optional volume correction.
- [GeometryScriptingCore] Exposed UV distortion metrics to Blueprint and Python. This adds GetMeshUVDistortionMetrics: per-triangle Sander L2 / L-infinity stretch, elliptical eccentricity, and texel density (wrapping FUVMetrics), with an optional mesh selection.
- [Modeling] Vertex Sculpt Tools now has optional proportional brush size steps for brush size hotkeys [/]. When active, hotkeys change the radius by a percentage of its current value (5%, or 2% for the small-step actions) instead of a fixed fraction of the target-size-based range:
  
  - UBaseBrushTool: Increases the max size the brush-size hotkeys can reach in specify-radius mode from 1000 to 50000, matching the BrushRadius ClampMax (this affects attribute paint, skin weights, and water input paint tools).
  - FBrushToolRadius: Increases the adaptive-size hotkey cap from 1.0 to 10.0, matching the AdaptiveSize ClampMax (this affects the sculpt/paint tools' size hotkeys, including Dynamic Mesh Sculpt).
- [GeometryScript] Exposed Smooth hole-fill method in FillAllMeshHoles.
- [Modeling] Sculpt tools: Added a Show Brush on Surface option on the vertex sculpt tool and attribute/weight-map paint tools. This draws the brush radius and falloff rings where the brush region boundary (sphere or cylinder) intersects the rendered surface.
- Added a progress bar with cancel to the modeling mode's split tool.
- [Geometry Script] Added bulk BVH queries to the geometry script. Supports find nearest points and closest ray hits for a list of positions.

**Fixes:**

- Fixed fatal FName length check when writing a mesh that carried a long skin weight profile name.
- Fixed a data race that could cause a crash or skin weights to be missing when converting skeletal mesh to dynamic mesh.
- [Geometry Script] Fixed an issue where AppendSimpleExtrudePolygon duplicated the top path point.
- [ModelingTools] Vertex Sculpt: Now hides the non-functional Strength property on the Move brush and has it ignore hotkeys and B+drag gesture.
- [ModelingTools] Fixed a MeshSelectionTool assert when a brush stroke was interrupted.
- [GeometryScript] Fixed various crashes that were mostly related to unhandled invalid element IDs.
- [GeometryScript] Fixed revolve primitive crashes when the revolve produces no attributes.
- GeometryScript: Fixed a crash on invalid PolyGroup layer access. Added FGeometryScriptGroupLayer::CheckExists to range/validity-check a group layer against a mesh.
- [Modeling] MeshSelectionTool: Fixed a crash when an action hotkey was pressed during a brush stroke.
- [Modeling] Removed an unsupported option from Lattice Deformer's Gizmo Coordinate System dropdown. (UCombinedTransformGizmo does not support Screen coordinates.)
- [GeometryScript] Now rebuilds GeneratedDynamicMeshActor when one of its components is moved with the editor gizmo.
- [Modeling Tools] Hardened physics / collision geometry tools to handle actorless components.
- Fixed Geometry Script mesh selections that shared data across copies. Set, Clear and Combine methods now un-share before modifying.

#### Python

**New:**

- Edit, modify and edit_each on Unreal containers, plus edit_property/modify_property on objects and structs.
- Native FInstancedStruct and InstancedPropertyBag support.
- New unreal.get_world_subsystem, get_game_instance_subsystem and get_local_player_subsystem.
- Verse and Scene Graph tools can now be called from Python.

**Fixes:**

- Fixed an issue so that In-place operators on unreal.Array and unreal.Set no longer return None.
- Fixed an issue where scripts that call editor-only logic outside the editor now raise an error instead of crashing.
- Python now starts at editor boot in cooked editors, so the engine’s Python toolsets are available before a project turns on Python.

### MCP Updates and Fixes

**New: **

- Added the PCG toolset.
- Added the Unreal Assistant context and skill toolsets.
- Creative device tools are always registered through the new Creative Device subsystem, which replaces DeviceToolset.
- Added missing entity tools. ntity tools can now edit a Verse prefab’s template hierarchy.
- Entity/prefab tools and Verse source tools have been moved into editor subsystems that are both AI-callable and Python-callable.
- New Verse Tags tools now list Verse tags, and can edit them on actors.
- Verse paths are supported in Python (unreal.VersePath) and in tool parameters. Invalid paths are rejected with a reason.
- Python scripts can call other tools with toolset_registry.execute_tool from inside execute_python.
- execute_python returns cleaner results: Strings come back unchanged and other values come back as JSON, no longer as a Python repr().
- Agents can see and stop background tool calls, and each tool call gets its own undo buffer, so overlapping calls can still be rolled back.
- Tool descriptions now reach the agent in UEFN.
- Stricter tool input: Unknown or misspelled arguments and out-of-range values are rejected; they used to be silently ignored.

**Fixes: **

- Fixed the mesh material assignment through the MCP toolsets.
- DeviceToolset now handles wrapper objects in Verse @editable fields.
- Fixed a crash on editor exit.
- Fixed texture dimensions for Verse toolset assignments.

**Upgrade Notes:**

- The programmatic toolset is retired; use execute_python instead. execute_python now does what execute_tool_script did: it calls tools, finds them with search_symbols/get_symbol, and returns JSON.

### Unreal Assistant

**New: **

- Added support for running a custom AI agent, such as Claude Code or Codex, in the Unreal Assistant panel instead of the Unreal Assistant service. The panel looks the same, but your agent provides the replies, the model, and the tool calls, using your own account with that agent's provider. While an external agent is selected, the panel sends your chat to that agent, not to the Unreal Assistant service.

### Verse

**New:**

- [SpatialMath] Updated the Verse templates to use Verse.org/SpatialMath
- BitShift Operators: Verse Intrinsic API` BitShiftLeft(:int, :int)`, `BitShiftRight(:int, :int)`.
  
  - Implemented as decides, fails if:
    
    - Left shift has a negative count
    - Right shift has a negative count
  - Runtime error for int overflow in both VMs:
    
    - BPVM overflows at 1 << 63
    - VVM overflows at 1 << 1048576
  - More info with examples can be found here: [https://verselang.github.io/book/04_operators/#bit-shift-operations](https://verselang.github.io/book/04_operators/#bit-shift-operations)

- In projects with Scene Graph, skeletal meshes can now be added to entities as mesh_component classes without Scene Graph Animation (Experimental). New projects have Use Skeletal Meshes as Mesh Components enabled by default, and existing projects can opt in under Project Settings > Verse > Use Skeletal Meshes as Mesh Components.

**Fixes:**

- Fixed an issue where entities that have been SetPresentableTo specific players would appear to new players that joined the session afterwards.
- [Verse persistence] Fixed a void value persistence for the VerseVM and made void value persistence compatible between the two VMs.
- [VersePersistence] Fixed a VerseVM issue where adding a new key to a persisted map did not always trigger persistence.
- Fixed `Ambiguous identifier` errors that occurred when a file imported both the module that defined a type and a module that aliased it. The alias and its target now resolve as one type, and the target wins.
- Fixed an issue that occurred when the spawn macro was used to call a parametric suspends function.
- Fixed an issue where the first macro was not treated as fallible when it had no fallible filters or body.
- Fixed a server crash when a Verse runtime error happened during an NPC action.

#### API

**New:**

- The experimental Perception API (Verse.org/Perception) now uses entity_handle and component_handle to refer to entities and components in perception events:
  
  - Events: sense_detection_event.DetectedEntity is now an entity_handle. Each sense event (sight_detection_event, hearing_detection_event, touch_detection_event) carries Emitter as a component_handle of that sense's emitter component. Detector is a new detector handle: sight_detector_handle, hearing_detector_handle or touch_detector_handle.
  - Live data: GetCurrentSightData, GetCurrentHearingData and GetCurrentTouchData are now called on the event's detector handle, passing the event's Emitter.
  - Attribution: GetRepresentedEntity on the sight, hearing and touch emitter components now returns an entity_handle. Use the new experimental MakeEntityHandle(Target:entity) in /Verse.org/SceneGraph to build one — for example, when overriding GetRepresentedEntity to attribute detections to another entity.
  - Wider sight cones: sight_detector_component.HalfAngle can now be up to pi (previously pi/2). Above pi/2 the sight cone reaches behind the detector.

**/Verse.org/SpatialMath** (see Moving to /Verse.org/SpatialMath above)

- These APIs now also accept the /Verse.org/SpatialMath types, alongside the old ones:
  
  - `fort_character`: `TeleportTo(position, rotation)` and `GetGlobalViewTransform`
  - `fort_vehicle`: `TeleportTo(position, rotation)`
  - `agent`: `Respawn(transform)`
  - Creative props: `SpawnProp(transform)` and `SpawnProp(position, rotation)`
  - `keyframe_delta`: `DeltaTransform`, for creative prop animations
- Generated property interfaces, and the 2D parameters reflected from particle systems, PCG, type assets and input actions, now use `vector2` and `vector2i` from /UnrealEngine.com/Temporary/UI.

#### Language

**Fixes:**

- Fixed an issue where a `first` expression with only a generator, such as `first{X : Xs}`, was not treated as an expression that can fail.

#### Tools

**Fixes:**

- Fixed some issues with copy/paste for verse tag constructs.

## Lore Updates and Fixes

**New:**

- Automatic backups now additionally trigger when you save Verse files in VS Code. We've also added a setting to control them in case you prefer that the behavior stay as it has been.
- Check-in Changes and Sync Latest are now renamed in the UI to Commit and Sync to better align with Lore terminology throughout the ecosystem.
- Improved the speed of reloading the world after you sync or revert.

**Fixes:**

- Fixed an issue where some projects showed that a Lore project was not usable due to incorrectly syncing to the wrong automatic personal branch.
- Fixed a crash that could occur while the Submit window was open.
- Fixed an issue where the Revision Control Settings window resized while you scrolled the logs.
- Fixed an issue where reverting from the Verse Explorer unlocked a file checked out by another user.
- Fixed an issue where assets associated with a locked level weren't reverted automatically when you tried to rename the level.

#### Branch Explorer

**New:**

- Redesigned revision nodes in the branch graph as pill-shaped event nodes with hover and selected states.
- Added a checkmark to the label of the branch you're synced to.
- Updated the archive icon style in the branch graph.
- Double-clicking a branch name tag in the graph now switches you to that branch, matching the branch list.
- Now hides the context menu for other users' personal branches.
- The branch graph now makes fewer revision history requests, including when you archive or reveal a branch, and re-renders less while it resolves missing parent revisions.
- The ability to include forward slashes in branch names was added.

**Fixes:**

- Fixed an issue where you couldn't sync to another revision through the branch graph.
- Fixed an issue where Switch to Branch and Merge from Branch were missing for archived branches in the branch graph.
- Fixed an issue where a revealed local copy of a remotely deleted branch became hidden after a refresh.
- Fixed an issue where remote revisions never loaded for a branch whose local copy was behind its remote copy.

#### Branch History

**Fixes:**

- Fixed an issue where actors and assets stayed in the Not at the Head Revision state after you synced to the latest revision.

## Upgrade Notes

### Platform

**Upgrade Notes:**

- [Asset Registry] Bumped the asset registry version so the editor rebuilds its asset registry cache on the first launch after upgrading.

### UEFN

#### Editor

**API Change:**

- There was a double translation happening when `bShowPipelineStacksConfigurationDialog = true`.

#### In-Game UI

**Upgrade Notes:**

- Widgets saved before this update with 44.00 stay broken until they are repaired and saved with it. Follow these steps to resolve the issue:

1. Open the Widget Blueprint and go to the View Bindings panel.
2. Find the binding where the conversion function argument has been split. It shows the struct pin combined again (for example, Translation), with red entries for its old split pins (for example, Translation_X, Translation_Y).
3. Right-click the struct pin and choose Split Struct Pin. The red entries go away.
4. Set the values or bindings on the split pins again. They're reset to their defaults; previous values aren't recovered.
5. Compile and save the widget.

If you no longer need the pin split, right-click each red entry and choose Remove the Orphaned Struct Pin instead, then compile and save.

### Verse

#### API

**Upgrade Notes:**

- Reading the detected entity: DetectedEntity is an entity_handle.
  
  - Get the entity in a failure context: `if (Target := Event.DetectedEntity.GetEntity[]) { ... }`
  - Reading the emitter or detector component: Emitter and Detector are handles. Use GetComponent[]: `if (Emitter := Event.Emitter.GetComponent[]) { ... }`
  - Polling live data: The detector components no longer expose GetCurrentData. Keep the Detector and Emitter handles from a received event and call the accessor on the handle: `if (Data := Event.Detector.GetCurrentSightData[Event.Emitter]) { ... } `It fails when the detection is no longer active, as before.
  - Overriding GetRepresentedEntity: Change the return type to entity_handle and wrap the entity with MakeEntityHandle: `GetRepresentedEntity():entity_handle = MakeEntityHandle(Wielder)` Code that calls `GetRepresentedEntity()` and needs the entity should use `GetRepresentedEntity().GetEntity[]`.
  - Custom senses that subclass sense_detection_event: the inherited DetectedEntity field is now an entity_handle. Build it with `MakeEntityHandle(...)` when constructing the event. Your own event's Emitter and Detector fields can keep whatever types you declared.
  - `hearing_emitter_component.ParticipatesInBroadphase` is no longer visible to subclasses. It was never meant to be overridden by creators.
  - Sight cones: a HalfAngle value above pi/2 used to be clamped to pi/2 and now takes effect. If your content sets a value above pi/2, the cone gets wider, and can reach behind the detector if the value is close to pi.

#### Language

**Upgrade Notes:**

- A `first` with only a generator can now fail, so it is no longer accepted on the right side of `set` or as a map literal key (error 3502). Store the result in a constant first.
  
  - Before: `set Y = first{X : Xs} M := map{first{X : Xs} => 1}`
  - After: `Value := first{X : Xs} set Y = Value M := map{Value => 1}`
