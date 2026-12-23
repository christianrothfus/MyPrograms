package heuristics.compositeHeuristics;

import gameClasses.board;
import gameClasses.tile;
import heuristics.abstractHeuristic;
import heuristics.boardHeuristics.*;
import heuristics.tileHeuristics.*;

import java.util.ArrayList;

// This heuristic allows for a custom combination of the other heuristics.
// This heuristic constructs layers of arrays with the given rewards.

public class customHeuristic extends abstractHeuristic{

    private ArrayList<abstractBoardHeuristic> boardHeuristics = new ArrayList<abstractBoardHeuristic>();
    private ArrayList<abstractTileHeuristic> tileHeuristics = new ArrayList<abstractTileHeuristic>();

    private final int cornerReward;
    private final int gameOverReward;
    private final int maxTileReward;

    private final int emptyTileReward;
    private final int mergableReward;
    private final int stepReward;

    public customHeuristic(int[] rewards) {

        emptyTileReward = rewards[0];
        mergableReward = rewards[1];
        stepReward = rewards[2];
                
        if (emptyTileReward != 0) {tileHeuristics.add(new emptyTileHeuristic(emptyTileReward));}
        if (mergableReward != 0) {tileHeuristics.add(new tileMergableHeuristic(mergableReward));}
        if (stepReward != 0) {tileHeuristics.add(new tileStepHeuristic(stepReward));}

        cornerReward = rewards[3];
        maxTileReward = rewards[4];
        gameOverReward = rewards[5];

        if (cornerReward != 0) {boardHeuristics.add(new cornerHeuristic(cornerReward));}
        if (gameOverReward != 0) {boardHeuristics.add(new gameOverHeuristic(gameOverReward));}
        if (maxTileReward != 0) {boardHeuristics.add(new maxTileHeuristic(maxTileReward));}

    }

    public customHeuristic(int[] rewards, int[] modifiers) {
        cornerReward = rewards[0];
        gameOverReward = rewards[1];
        maxTileReward = rewards[2];

        if (cornerReward != 0) {boardHeuristics.add(new cornerHeuristic(cornerReward));}
        if (gameOverReward != 0) {boardHeuristics.add(new gameOverHeuristic(gameOverReward));}
        if (maxTileReward != 0) {boardHeuristics.add(new maxTileHeuristic(maxTileReward));}

        emptyTileReward = rewards[3];
        mergableReward = rewards[4];
        stepReward = rewards[5];
                
        if (emptyTileReward != 0) {tileHeuristics.add(new emptyTileHeuristic(emptyTileReward));}
        if (mergableReward != 0) {tileHeuristics.add(new tileMergableHeuristic(mergableReward));}
        if (stepReward != 0) {
            tileStepHeuristic stepHeuristic = new tileStepHeuristic(stepReward);
            stepHeuristic.setMinimumSizeCuttof(modifiers[0]);
            stepHeuristic.setStepSizeCutoff(modifiers[1]);
        }
    }

    public float calculateValue(board stateEvaluating) {
        float stateScore = 0;

        for (abstractBoardHeuristic boardHeuristic : boardHeuristics) {
            stateScore += boardHeuristic.calculateValue(stateEvaluating);
        }

        for (int row=1; row<=4; row++) {
            for (int col=1; col<=4; col++) {
                tile tileEvaluating = stateEvaluating.getTile(row, col);

                for (abstractTileHeuristic tileHeuristic : tileHeuristics) {
                    stateScore += tileHeuristic.calculateValue(tileEvaluating);
                }
            }
        }

        return stateScore;
    }

    public String toString() {
        String returnString = "Custom Heuristic";
        returnString += "\n\tEmpty tile reward: " + this.emptyTileReward;
        returnString += "\n\tAdjacent mergable tiles reward: " + this.mergableReward;
        returnString += "\n\tAdjacent step tiles reward: " + this.stepReward;

        returnString += "\n\tCorner reward: " + this.cornerReward;
        returnString += "\n\tMax tile reward: " + this.maxTileReward;
        returnString += "\n\tGame loss penalty: " + this.gameOverReward;

        return returnString;
    }
}
