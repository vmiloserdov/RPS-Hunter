# RPS Hunter

A simple Rock-Paper-Scissors web game where the AI actually learns how you play and tries to beat you.

### How it works

- **Learning Phase (Rounds 1–10):** The AI plays randomly to gather data on your moves.  
- **Hunting Phase (Round 11+):** The AI predicts your next move using a simple Markov model—tracking what you tend to play after each previous move—and counters it.  

The longer you play, the more it adapts to your patterns.

### Features
- Single-page web interface
- Real-time stats (wins, losses, draws, move frequencies)
- Reset button to start a fresh session
- Fully client-server with Flask backend

### Note
I have used AI to write this md file, and to understand how to use Flask, as this is my first time working with it. Idea and implementation is mine. 