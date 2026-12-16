package searchNodes;

import java.util.ArrayList;

import gameClasses.board;
import gameClasses.tile;
import heuristics.abstractHeuristic;

// This node type searches all states to the given max depth.

public class depthNode extends abstractNode {

    public depthNode(int depth, int maxDepth, abstractHeuristic heuristic) {
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;
    }

    public depthNode(board leafState, int depth, int maxDepth, abstractHeuristic heuristic) {
        this.connectedState = leafState;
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
        ArrayList<abstractNode> childContainer = childNodes.get(moveDirection);

        for (tile emptyTile : preSpawnBoard.getEmptyTiles()) {
            for (int valueSpawning : new int[] {1, 2}) {
                board nodeBoard = preSpawnBoard.copyBoard();
                nodeBoard.spawnTile(emptyTile.getRow(), emptyTile.getCol(), valueSpawning);
                childContainer.add(new depthNode(nodeBoard, depth + 1, maxDepth, this.heuristic));
            }
        }
    }

}
