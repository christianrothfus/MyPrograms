package searchNodes;

import gameClasses.board;
import gameClasses.tile;
import heuristics.abstractHeuristic;

public class breadthNode extends abstractNode {

    public breadthNode(board leafState, int depth, int maxDepth, abstractHeuristic heuristic) {
        this.rootState = leafState;
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;

        if (this.depth < maxDepth) {
            createChildBranches();
        }

        setStateValue(calculateValue());
        this.childNodes.clear();
    }

    // Populates each of the child nodes for the given direction
    public void populateLeaves(board preSpawnBoard, String moveDirection) {
        for (tile emptyTile : preSpawnBoard.getEmptyTiles()) {
            for (int valueSpawning : new int[] {1, 2}) {
                board nodeBoard = preSpawnBoard.copyBoard();
                nodeBoard.spawnTile(emptyTile.getRow(), emptyTile.getCol(), valueSpawning);
                childNodes.get(moveDirection).add(new breadthNode(nodeBoard, depth + 1, maxDepth, this.heuristic));
            }
        }
    }

    // Determines the value for the node by either using a heuristic or evaluating the value of it's children
    public float calculateValue() {
        if (this.depth == maxDepth) {
            return heuristic.calculateValue(rootState);
        }

        float minimaxScore = -1000;

        for (String moveKey : childNodes.keySet()) {
            float moveScore = calculateAverageChildValue(childNodes.get(moveKey));

            if (moveScore > minimaxScore) {
                minimaxScore = moveScore;
                setRecommendation(moveKey);
            }
        }

        return minimaxScore;
    }
}
