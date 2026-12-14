package heuristics.tileHeuristics;

import gameClasses.tile;

public abstract class abstractTileHeuristic {
    protected float reward;
    public abstract float calculateValue(tile tileEvaluating);
}
