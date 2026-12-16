package searchNodes;

import gameClasses.board;
import gameClasses.tile;
import heuristics.abstractHeuristic;

import java.util.ArrayList;

// This node searches nodes to the given max depth.
// However, each moveDirection has it's children evaluated.
// If a node's value based on the children is less than the best move by more than the acceptable margin it is not explored further.

public class pruningNode extends abstractNode {
    private float acceptableMargin = 0;
    private float bestMoveScore = -1_000_000;

    public pruningNode(int depth, int maxDepth, abstractHeuristic heuristic) {
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;
    }

    public pruningNode(board leafState, int depth, int maxDepth, abstractHeuristic heuristic) {
        this.connectedState = leafState;
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;

        setStateValue(heuristic.calculateValue(leafState));
    }

    public void populateLeaves(board preSpawnBoard, String moveDirection) {
        ArrayList<abstractNode> childContainer = childNodes.get(moveDirection);

        for (tile emptyTile : preSpawnBoard.getEmptyTiles()) {
            for (int valueSpawning : new int[] {1, 2}) {
                board nodeBoard = preSpawnBoard.copyBoard();
                nodeBoard.spawnTile(emptyTile.getRow(), emptyTile.getCol(), valueSpawning);
                childContainer.add(new depthNode(nodeBoard, depth + 1, maxDepth, this.heuristic));
            }
        }

        float moveValue = calculateWorstChildAverage(childContainer, depth);
        if (moveValue - bestMoveScore > acceptableMargin && maxDepth - this.depth >= 1) {
            for (abstractNode child : childContainer) {
                child.createChildBranches();
            }
        }
    }
}
