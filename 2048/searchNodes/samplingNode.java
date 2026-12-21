package searchNodes;

import gameClasses.board;
import gameClasses.tile;
import heuristics.abstractHeuristic;

import java.util.ArrayList;

// Like the depth node, this searches nodes to the given max depth.
// However, nodes are filtered out at random.
// The likelihoods below represent the likelihood that a node is searched based on its value.

public class samplingNode extends abstractNode {
    private float test2Likelihood = (float) 0.75;
    private float test4Likelihood = (float) 0.25;

    public samplingNode(int depth, int maxDepth) {
        this.depth = depth;
        this.maxDepth = maxDepth;
    }

    public samplingNode(int depth, int maxDepth, abstractHeuristic heuristic) {
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;
    }

    public samplingNode(board board, int depth, int maxDepth, abstractHeuristic heuristic) {
        this.connectedBoard = board;
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;

        if (this.depth < maxDepth) {
            createChildBranches();
        }

        this.childNodes.clear();
    }

    public void populateLeaves(board preSpawnBoard, String moveDirection) {
        ArrayList<abstractNode> childContainer = childNodes.get(moveDirection);

        for (tile emptyTile : preSpawnBoard.getEmptyTiles()) {
            for (int valueSpawning : new int[] {1, 2}) {

                // This condition ensures that we don't accidentally sample down to 0 nodes
                if (childContainer.size() > 1) {
                    if (valueSpawning == 1 && Math.random() > test2Likelihood) {continue;}
                    else if (valueSpawning == 2 && Math.random() > test4Likelihood) {continue;}
                }

                board nodeBoard = preSpawnBoard.copyBoard();
                nodeBoard.spawnTile(emptyTile.getRow(), emptyTile.getCol(), valueSpawning);

                samplingNode newChild = new samplingNode(nodeBoard, depth + 1, maxDepth, this.heuristic);
                childContainer.add(newChild);

                totalChildren += newChild.getChildCount() + 1;
            }
        }
    }

    public String toString() {
        String returnString = "Sampling Node";
        returnString += "\n\t Depth: " + maxDepth;
        returnString += "\n\t Spawn 2: " + (test2Likelihood * (float) 100) + "%";
        returnString += "\n\t Spawn 4: " + (test4Likelihood * (float) 100) + "%";
        return returnString;

    }
}
