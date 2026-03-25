"""

"""

import random
from flask import Flask, request, jsonify, send_from_directory

# Create the flask app, static folder to serve files directly
app = Flask(__name__, static_folder="static")

# Global var to hold the entire history in memory
state = dict()


def init_state():
    """
    Initialize the state of the game
    """

    global state
    state = {
        "round": 1,
        "phase": "learning",

        # IMPORTANT: Wins and losses are from the perspective of the player
        "wins": 0,
        "losses": 0,
        "draws": 0, 

        # How many times the player used each thing
        "freq": {"R": 0, "P": 0, "S": 0},
        "markov": {
            "R": {"R": 0, "P": 0, "S":0},
            "P": {"R": 0, "P": 0, "S":0},
            "S": {"R": 0, "P": 0, "S":0},
        },

        "last_human": None,
        "history": []
    }



BEATS   = {"R": "S", "P": "R", "S": "P"} # What does the given move defeat
COUNTER = {"R": "P", "P": "S", "S": "R"} # What defeats the given move


def ai_choose():
    choices = ["R", "P", "S"]
    
    if (state["phase"] == "learning"):
        return random.choice(choices)
    
    local_scores = dict(state["freq"])

    prev = state["last_human"]
    if prev is not None:
        # Get the history of what player has been doing after this move
        row = state["markov"][prev]
        row_total = sum(row.values())
        if row_total > 0:
            # Total number of moves
            n = len(state["history"])
            
            for choice in choices:
                # Try to predict the best move from the overall frequency
                # as well as markov table
                local_scores[choice] += 2 * (row[choice] / row_total)

    prediction = max(local_scores, key=local_scores.get)
    return COUNTER[prediction]



def outcome(human, ai):
    if human == ai:
        return "D"
    elif BEATS[human] == ai:
        return "W"
    else:
        return "L"
    

# Root directory for Flask 
@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/play", methods=["POST"])
def play():
    """
    Receive the player's move, run one round of game logic, return the result
    Body JSON: { "move": "R" | "P" | "S" }
    """

    curr_move = request.json.get("move")
    if curr_move not in ("R", "P", "S"):
        return jsonify({"Error: Invalid move"}), 400
    

    state["freq"][curr_move] += 1
    if state["last_human"]:
        state["markov"][state["last_human"]][curr_move] += 1

    
    if state["phase"] == "learning" and state["round"] >= 11:
        state["phase"] = "hunting"

    
    ai_response = ai_choose()
    result = outcome(curr_move, ai_response)

    if result == "W":   
        state["wins"]   += 1
    elif result == "L": 
        state["losses"] += 1
    else:               
        state["draws"]  += 1

    state["history"].append({"round": state["round"], "human": curr_move, "ai": ai_response, "result": result})
    state["last_human"] = curr_move

    state["round"] += 1

    return jsonify({
        "human":   curr_move,
        "ai":      ai_response,
        "result":  result,
        "round":   state["round"],
        "phase":   state["phase"],
        "wins":    state["wins"],
        "losses":  state["losses"],
        "draws":   state["draws"],
        "freq":    state["freq"],
    })



@app.route("/api/reset", methods=["POST"])
def reset():
    init_state()
    return jsonify({"status": "ok"})




@app.route("/api/state", methods=["GET"])
def get_state():
    """
    Get current state
    """
    return jsonify({
        "round":   state["round"],
        "phase":   state["phase"],
        "wins":    state["wins"],
        "losses":  state["losses"],
        "draws":   state["draws"],
        "freq":    state["freq"],
    })



# Start the game
init_state()
if __name__ == "__main__":
    app.run(debug=True, port=5050)