package heuristics;

import gameClasses.board;

public abstract class abstractHeuristic {
    public abstract float calculateValue(board stateEvaluating);
}
