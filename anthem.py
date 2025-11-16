from midiutil import MIDIFile
import os

# Мелодия гимна Украины (ноты и длительности)
NOTES = [
    ("E4", 1), ("F#4", 1), ("G#4", 1), ("A4", 2),
    ("B4", 1), ("A4", 1), ("G#4", 1), ("F#4", 2),
    ("E4", 1), ("D#4", 1), ("E4", 1), ("F#4", 2),
    ("G#4", 1), ("F#4", 1), ("E4", 1), ("D#4", 2),
    ("E4", 1), ("F#4", 1), ("G#4", 1), ("A4", 2),
    ("B4", 1), ("C#5", 1), ("B4", 1), ("A4", 2),
    ("G#4", 1), ("F#4", 1), ("E4", 1), ("F#4", 2),
    ("E4", 4)
]

# Текст гимна (по слогам)
LYRICS = [
    "Ще не вмер-", "ла Ук-", "ра-", "їни",
    "і сла-", "ва, і во-", "ля,",
    "ще нам, бра-", "ття мо-", "лодії,",
    "усміх-", "не-", "ться до-", "ля.",
    "Зги-", "нуть наші", "во-", "рожень-", "ки,",
    "як роса", "на со-", "нці,",
    "запа-", "ну-", "єм і ми,", "брат-", "тя,",
    "у сво-", "їй сто-", "ро-", "нці."
]

def create_midi(filename="anthem_ukraine.mid"):
    midi = MIDIFile(1)
    track = 0
    time = 0
    midi.addTrackName(track, time, "Гімн України")
    midi.addTempo(track, time, 100)
    
    # Добавляем ноты
    for i, (note, duration) in enumerate(NOTES):
        midi.addNote(track, 0, midiutil.MIDIFile.note_to_number(note), time, duration, 100)
        # Добавляем текст как комментарий
        if i < len(LYRICS):
            midi.addText(track, time, LYRICS[i])
        time += duration
    
    os.makedirs(os.path.dirname(filename), exist_ok=True) if '/' in filename else None
    with open(filename, "wb") as f:
        midi.writeFile(f)
    print(f"Гімн збережено: {filename}")
    print("Відтворіть у будь-якому MIDI-плеєрі!")

def main():
    print("Генератор гімну України (MIDI)")
    print("Мелодія: 'Ще не вмерла України...'")
    filename = input("Ім'я файлу (anthem_ukraine.mid): ").strip() or "anthem_ukraine.mid"
    create_midi(filename)

if __name__ == "__main__":
    main()
