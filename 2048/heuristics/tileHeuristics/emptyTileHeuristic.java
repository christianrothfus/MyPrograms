package heuristics.tileHeuristics;

import gameClasses.tile;

// This heuristic checks a tile to see if it is empty.
// If the tile is empty it returns the reward. Otherwise it returns 0.

public class emptyTileHeuristic extends abstractTileHeuristic {
    public emptyTileHeuristic(float reward) {this.reward=reward;}
    public float calculateValue(tile tileEvaluating) {
        if (tileEvaluating.getValue() == 0) {
            return reward;
        }

        return 0;
    }
}
