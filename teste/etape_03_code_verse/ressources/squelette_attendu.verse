using { /Fortnite.com/Devices }
using { /Verse.org/Simulation }
using { /UnrealEngine.com/Temporary/Diagnostics }

beacon_round_manager := class(creative_device):
    @editable
    Beacons : []capture_area_device = array{}

    @editable
    ValidationLights : []customizable_light_device = array{}

    @editable
    ValidationAudio : audio_player_device = audio_player_device{}

    @editable
    RoundTimer : timer_device = timer_device{}

    @editable
    StatusHud : hud_message_device = hud_message_device{}

    @editable
    TimeoutHud : hud_message_device = hud_message_device{}

    @editable
    EndGameDevice : end_game_device = end_game_device{}

    OnBegin<override>()<suspends>:void=
        # À compléter
