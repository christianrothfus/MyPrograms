package heuristics.compositeHeuristics;

import gameClasses.board;
import gameClasses.tile;
import heuristics.abstractHeuristic;
import heuristics.boardHeuristics.*;
import heuristics.tileHeuristics.*;

import java.util.ArrayList;

public class customHeuristic extends abstractHeuristic{
    // The heuristics holders
    private ArrayList<abstractBoardHeuristic> boardHeuristics = new ArrayList<abstractBoardHeuristic>();
    private ArrayList<abstractTileHeuristic> tileHeuristics = new ArrayList<abstractTileHeuristic>();

    public customHeuristic(int[] rewards) {
        final int cornerReward = rewards[0];
        final int gameOverReward = rewards[1];
        final int maxTileReward = rewards[2];

        if (cornerReward != 0) {boardHeuristics.add(new cornerHeuristic(cornerReward));}
        if (gameOverReward != 0) {boardHeuristics.add(new gameOverHeuristic(gameOverReward));}
        if (maxTileReward != 0) {boardHeuristics.add(new maxTileHeuristic(maxTileReward));}

        final int emptyTileReward = rewards[3];
        final int mergableReward = rewards[4];
        final int stepReward = rewards[5];
                
        if (emptyTileReward != 0) {tileHeuristics.add(new emptyTileHeuristic(emptyTileReward));}
        if (mergableReward != 0) {tileHeuristics.add(new tileMergableHeuristic(mergableReward));}
        if (stepReward != 0) {tileHeuristics.add(new tileStepHeuristic(stepReward));}
    }

    public customHeuristic(int[] rewards, int[] modifiers) {
        final int cornerReward = rewards[0];
        final int gameOverReward = rewards[1];
        final int maxTileReward = rewards[2];

        if (cornerReward != 0) {boardHeuristics.add(new cornerHeuristic(cornerReward));}
        if (gameOverReward != 0) {boardHeuristics.add(new gameOverHeuristic(gameOverReward));}
        if (maxTileReward != 0) {boardHeuristics.add(new maxTileHeuristic(maxTileReward));}

        final int emptyTileReward = rewards[3];
        final int mergableReward = rewards[4];
        final int stepReward = rewards[5];
                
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
}
