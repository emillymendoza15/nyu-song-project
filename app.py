import streamlit as st
import numpy as np
import simpleaudio as sa
import time

st.set_page_config(page_title="A Song for NYU", layout="centered")

st.title("🎶 A Song for NYU")
st.caption("A coded musical reflection about growth, ambition, and New York City")

# -------------------------------
# Audio Function
# -------------------------------
def play_tone(freq, duration=0.4, volume=0.3):
    fs = 44100
    t = np.linspace(0, duration, int(fs * duration), False)
    tone = np.sin(freq * t * 2 * np.pi)
    audio = tone * (2**15 - 1) * volume
    audio = audio.astype(np.int16)
    sa.play_buffer(audio, 1, 2, fs).wait_done()

# -------------------------------
# Lyrics + Notes
# -------------------------------
song = [
    {
        "title": "Verse 1",
        "lyrics": [
            "I was seven years old, city lights in my eyes",
            "Dreams louder than traffic under neon skies",
            "Didn’t know the name yet, just knew it felt right",
            "In the city that never sleeps, I learned to fight"
        ],
        "notes": [261, 293, 329, 349],  # Calm, reflective
        "tempo": 0.5
    },
    {
        "title": "Chorus",
        "lyrics": [
            "In the city that never sleeps, I stay wide awake",
            "Chasing knowledge, chasing purpose, every step I take",
            "From a kid with a dream to the future I see",
            "NYU on my mind, becoming the best version of me"
        ],
        "notes": [392, 440, 523, 587],  # Brighter, higher
        "tempo": 0.4
    },
    {
        "title": "Verse 2",
        "lyrics": [
            "I carried more than books, I carried weight",
            "Long nights, real lessons, learning patience",
            "Education became freedom, not just a degree",
            "Every challenge shaped who I learned to be"
        ],
        "notes": [329, 349, 392, 440],
        "tempo": 0.45
    },
    {
        "title": "Outro",
        "lyrics": [
            "Seven years old, looking up at the sky",
            "Didn’t know how, didn’t know why",
            "But I knew one thing, honest and true",
            "That city felt like home — and I grew into NYU"
        ],
        "notes": [523, 587, 659, 784],
        "tempo": 0.35
    }
]

# -------------------------------
# UI Logic
# -------------------------------
if "section" not in st.session_state:
    st.session_state.section = 0

current = song[st.session_state.section]

st.subheader(current["title"])

for line in current["lyrics"]:
    st.write(line)

if st.button("▶ Play This Section"):
    for note in current["notes"]:
        play_tone(note, duration=current["tempo"])
        time.sleep(0.05)

col1, col2 = st.columns(2)

with col1:
    if st.button("⬅ Previous") and st.session_state.section > 0:
        st.session_state.section -= 1

with col2:
    if st.button("Next ➡") and st.session_state.section < len(song) - 1:
        st.session_state.section += 1

# -------------------------------
# Explanation Section
# -------------------------------
st.markdown("---")
st.subheader("🎼 About This Project")
st.write(
    """
This project uses Python-generated musical tones to represent my personal journey
toward higher education in New York City. Lower, slower tones represent my early
years, while higher notes and faster tempo reflect growth, ambition, and the
energy of the city that never sleeps.

Rather than using vocals, I chose coded tones to emphasize structure, logic, and
creative expression through programming. This project reflects how I view learning
as both technical and deeply personal.
"""
)
st.markdown("---")
st.subheader("🏙️ Why NYU")

st.write(
    """
NYU represents the kind of education I have been striving toward since I was seven years old—
one rooted in independence, diversity, and real-world experience. Learning in New York City
means being surrounded by different perspectives, constant motion, and opportunity at every
corner.

I am drawn to NYU because it embraces individuality and encourages students to grow not only
academically, but personally. I see NYU as the place where I can become the most educated,
self-aware, and resilient version of myself—shaped by both the classroom and the city
that never sleeps.
-Emily Mendoza Dominguez 
"""
)
