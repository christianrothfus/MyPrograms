package heuristics.boardHeuristics;

import gameClasses.board;
import heuristics.abstractHeuristic;

public abstract class abstractBoardHeuristic extends abstractHeuristic {
    protected float reward;

    public boolean heuristicActivated(board stateEvaluating) {
        if (this.calculateValue(stateEvaluating) != 0) {return true;}
        return false;
    }
}
