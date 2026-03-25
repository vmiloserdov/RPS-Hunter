# RPS Hunter

A simple Rock-Paper-Scissors web game where the AI actually learns how you play and tries to beat you.

### How it works

- **Rounds 1-10 (Learning Phase)**: The AI plays completely randomly so it can quietly collect data on your habits.
- **Round 11+ (Hunting Phase)**: The AI switches to prediction mode. It blends your overall move frequencies with transition patterns (what you usually play after Rock, after Paper, etc.) and always counters what it thinks you're most likely to throw.

The longer you play, the better it gets at reading you.

### Features
- Single-page web interface
- Real-time stats (wins, losses, draws, move frequencies)
- Reset button to start a fresh session
- Fully client-server with Flask backend

### Note
I have used AI to write this md file, and to understand how to use Flask, as this is my first time working with it. Idea and implementation is mine. 
