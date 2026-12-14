package searchNodes;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;

import gameClasses.board;
import heuristics.abstractHeuristic;

public abstract class abstractNode implements Comparable<abstractNode>{
    protected board rootState;
    protected int depth;
    protected int maxDepth;
    protected abstractHeuristic heuristic;

    private float nodeValue;
    private String nodeRecommendation;

    // Contains ArrayLists of child states for each of the moves that can be made
    protected HashMap<String, ArrayList<abstractNode>> childNodes = new HashMap<String, ArrayList<abstractNode>>();

    public board getState() {return this.rootState;}
    
    public float getStateValue() {return this.nodeValue;}
    protected void setStateValue(float newValue) {this.nodeValue = newValue;}

    public String getRecommendation() {return this.nodeRecommendation;}
    protected void setRecommendation(String recommendedMove) {this.nodeRecommendation = recommendedMove;}

    public void createChildBranches() {
        if (rootState.slideUpIsValid() == true) {
            board clonedBoard = rootState.copyBoard();
            clonedBoard.slideUp(false);

            childNodes.put("up", new ArrayList<abstractNode>());
            populateLeaves(clonedBoard, "up");
        }

        if (rootState.slideDownIsValid() == true) {
            board clonedBoard = rootState.copyBoard();
            clonedBoard.slideDown(false);

            childNodes.put("down", new ArrayList<abstractNode>());
            populateLeaves(clonedBoard, "down");
        }

        if (rootState.slideLeftIsValid() == true) {
            board clonedBoard = rootState.copyBoard();
            clonedBoard.slideLeft(false);

            childNodes.put("left", new ArrayList<abstractNode>());
            populateLeaves(clonedBoard, "left");
        }
        
        if (rootState.slideRightIsValid() == true) {
            board clonedBoard = rootState.copyBoard();
            clonedBoard.slideRight(false);

            childNodes.put("right", new ArrayList<abstractNode>());
            populateLeaves(clonedBoard, "right");
        }
    }

    // Returns a value for the batch of nodes based on their average value
    public float calculateAverageChildValue(ArrayList<abstractNode> nodesScoring) {
        float childScoreSum = 0;
        int childrenCount = 0;

        for (abstractNode child : nodesScoring) {
            childScoreSum += child.getStateValue();
            childrenCount++;
        }

        return childScoreSum / (float) childrenCount;
    }

    // Returns a value for the batch of nodes based on the average of the n worst values
    public float calculateWorstChildAverage(ArrayList<abstractNode> nodesEvaluating, int nodesCounting) {

        Collections.sort(nodesEvaluating);

        int arraySize = Math.min(nodesEvaluating.size(), nodesCounting);

        float scoreSum = 0;        
        for (int idx=0; idx<arraySize; idx++) {
            scoreSum += nodesEvaluating.get(idx).getStateValue();
        }

        return scoreSum / (float) arraySize;
    }

    public abstract float calculateValue();
    public abstract void populateLeaves(board boardPopulating, String movePopulating);

    public int compareTo(abstractNode otherNode)
    {
        if (this.nodeValue == otherNode.nodeValue)
            return 0;
        else if (this.nodeValue > otherNode.nodeValue)
            return 1;
        else
            return -1;
    }

}
