package searchNodes;

import java.util.ArrayList;
import java.util.HashMap;

import gameClasses.board;
import gameClasses.tile;
import heuristics.abstractHeuristic;

public class breadthNode {
    private board rootState;
    private int depth;
    private int maxDepth;

    private float nodeValue;
    private String nodeRecommendation;

    private abstractHeuristic heuristic;


    // Contains ArrayLists of child states for each of the moves that can be made
    HashMap<String, ArrayList<breadthNode>> childNodes = new HashMap<String, ArrayList<breadthNode>>();

    public breadthNode(board leafState, int depth, int maxDepth, abstractHeuristic heuristic) {
        this.rootState = leafState;
        this.depth = depth;
        this.maxDepth=maxDepth;
        this.heuristic = heuristic;

        if (this.depth < maxDepth) {
            createChildLeaves();
        }

        this.nodeValue = calculateValue();
        this.childNodes.clear();
    }

    public board getState() {return this.rootState;}
    public float getStateValue() {return this.nodeValue;}
    public String getRecommendation() {return this.nodeRecommendation;}

    public void setRecommendation(String recommendedMove) {this.nodeRecommendation = recommendedMove;}

    public void createChildLeaves() {
        if (rootState.slideUpIsValid() == true) {
            board clonedBoard = rootState.copyBoard();
            clonedBoard.slideUp(false);

            childNodes.put("up", new ArrayList<breadthNode>());
            populateLeaves(clonedBoard, "up");
        }

        if (rootState.slideDownIsValid() == true) {
            board clonedBoard = rootState.copyBoard();
            clonedBoard.slideDown(false);

            childNodes.put("down", new ArrayList<breadthNode>());
            populateLeaves(clonedBoard, "down");
        }

        if (rootState.slideLeftIsValid() == true) {
            board clonedBoard = rootState.copyBoard();
            clonedBoard.slideLeft(false);

            childNodes.put("left", new ArrayList<breadthNode>());
            populateLeaves(clonedBoard, "left");
        }
        
        if (rootState.slideRightIsValid() == true) {
            board clonedBoard = rootState.copyBoard();
            clonedBoard.slideRight(false);

            childNodes.put("right", new ArrayList<breadthNode>());
            populateLeaves(clonedBoard, "right");
        }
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

    // Returns a value for the batch of nodes based on their average value
    public float calculateAverageChildValue(ArrayList<breadthNode> nodesScoring) {
        float childScoreSum = 0;
        int childrenCount = 0;

        for (breadthNode child : nodesScoring) {
            childScoreSum += child.getStateValue();
            childrenCount++;
        }

        return childScoreSum / (float) childrenCount;
    }

    // Returns a value for the batch of nodes based on the average of the n worst values
    // public float calculateWorstChildAverage(ArrayList<breadthNode> nodesEvaluating, int nodesCounting) {}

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
