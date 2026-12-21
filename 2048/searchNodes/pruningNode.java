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

    public pruningNode(int depth, int maxDepth) {
        this.depth = depth;
        this.maxDepth = maxDepth;
    }

    public pruningNode(int depth, int maxDepth, abstractHeuristic heuristic) {
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;
    }

    public pruningNode(board board, int depth, int maxDepth, abstractHeuristic heuristic) {
        this.connectedBoard = board;
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;

        if (depth > maxDepth) {throw new Error("Created too many nodes");}

        setStateValue(heuristic.calculateValue(getBoard()));
    }

    public void populateLeaves(board preSpawnBoard, String moveDirection) {
        ArrayList<abstractNode> childContainer = childNodes.get(moveDirection);

        for (tile emptyTile : preSpawnBoard.getEmptyTiles()) {
            for (int valueSpawning : new int[] {1, 2}) {
                board nodeBoard = preSpawnBoard.copyBoard();
                nodeBoard.spawnTile(emptyTile.getRow(), emptyTile.getCol(), valueSpawning);
                childContainer.add(new pruningNode(nodeBoard, depth + 1, maxDepth, this.heuristic));
            }
        }

        float preGenerationMoveValue = calculateWorstChildAverage(childContainer, 5);
        if (preGenerationMoveValue - bestMoveScore > acceptableMargin && maxDepth - this.depth > 1) {
            for (abstractNode child : childContainer) {
                child.createChildBranches();
                totalChildren += child.getChildCount() + 1;
            }

            float postGenerationMoveValue = calculateValue();
            if (postGenerationMoveValue > this.bestMoveScore) {this.bestMoveScore = postGenerationMoveValue;}
        }

        else {totalChildren += childContainer.size();}
    }

    public void setMargin(float newMargin) {this.acceptableMargin = newMargin;}

    public void refreshValue() {
        this.totalChildren = 0;
        this.bestMoveScore = -1_000_000;

        if (this.depth < maxDepth) {
            createChildBranches();
        }

        setStateValue(calculateValue());
        this.childNodes.clear();
    }

    public String toString() {
        String returnString = "Pruning Node";
        returnString += "\n\tDepth: " + maxDepth;
        returnString += "\n\tPruning Margin: " + acceptableMargin;
        return returnString;
    }
}
