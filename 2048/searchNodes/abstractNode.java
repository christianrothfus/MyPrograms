package searchNodes;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;

import gameClasses.board;
import heuristics.abstractHeuristic;

public abstract class abstractNode implements Comparable<abstractNode>{
    protected board connectedBoard;
    protected int depth;
    protected int maxDepth;
    protected abstractHeuristic connectedHeuristic;

    private float nodeValue;
    private String nodeRecommendation;

    private String childEvaluationMethod = "averageWorst";
    private int childEvaluationModifier = 10;

    // Contains ArrayLists of child states for each of the moves that can be made
    protected HashMap<String, ArrayList<abstractNode>> childNodes = new HashMap<String, ArrayList<abstractNode>>();
    
    protected int totalChildren = 0;
    public int getChildCount() {return this.totalChildren;}

    public board getBoard() {return this.connectedBoard;}
    public void connectBoard(board newBoard) {this.connectedBoard = newBoard;}

    public abstractHeuristic getHeuristic() {return this.connectedHeuristic;}
    public void connectHeuristic(abstractHeuristic newHeuristic) {this.connectedHeuristic = newHeuristic;}
    
    public float getStateValue() {return this.nodeValue;}
    protected void setStateValue(float newValue) {this.nodeValue = newValue;}

    public String getRecommendation() {return this.nodeRecommendation;}
    protected void setRecommendation(String recommendedMove) {this.nodeRecommendation = recommendedMove;}

    public int getMaxDepth() {return this.maxDepth;}
    public void setMaxDepth(int newMaxDepth) {this.maxDepth = newMaxDepth;}

    public void setEvaluationMethod(String newMethod) {this.childEvaluationMethod = newMethod;}
    public void setEvaluationModifier(int newModifier) {this.childEvaluationModifier = newModifier;}

    // Creates the containers to hold the nodes being evaluated and then updates the node's value
    public void createChildBranches() {
        childNodes.clear();

        if (connectedBoard.slideUpIsValid() == true) {
            board clonedBoard = connectedBoard.copyBoard();
            clonedBoard.slideUp(false);

            childNodes.put("up", new ArrayList<abstractNode>());
            populateLeaves(clonedBoard, "up");
        }

        if (connectedBoard.slideDownIsValid() == true) {
            board clonedBoard = connectedBoard.copyBoard();
            clonedBoard.slideDown(false);

            childNodes.put("down", new ArrayList<abstractNode>());
            populateLeaves(clonedBoard, "down");
        }

        if (connectedBoard.slideLeftIsValid() == true) {
            board clonedBoard = connectedBoard.copyBoard();
            clonedBoard.slideLeft(false);

            childNodes.put("left", new ArrayList<abstractNode>());
            populateLeaves(clonedBoard, "left");
        }
        
        if (connectedBoard.slideRightIsValid() == true) {
            board clonedBoard = connectedBoard.copyBoard();
            clonedBoard.slideRight(false);

            childNodes.put("right", new ArrayList<abstractNode>());
            populateLeaves(clonedBoard, "right");
        }

        setStateValue(calculateValue());
        childNodes.clear();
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

        float averageScore = scoreSum / (float) arraySize;

        if (arraySize == 0) {
            System.out.println(this.connectedBoard);
            throw new Error("Node has no children");
        }
        if (Float.isNaN(averageScore)) {throw new Error("Average value of children is NaN");}

        return scoreSum / (float) arraySize;
    }

    // Determines the value for the node by either using a heuristic or evaluating the value of it's children
    public float calculateValue() {
        if (this.depth == maxDepth || connectedBoard.gameIsOver() == true) {
            return connectedHeuristic.calculateValue(connectedBoard);
        }

        float minimaxScore = -10_000;

        // Checking each move direction to see which is the best.
        for (String moveKey : childNodes.keySet()) {
            float moveScore;

            switch (childEvaluationMethod) {
                case "average":
                    moveScore = calculateAverageChildValue(childNodes.get(moveKey));
                    break;
                case "averageWorst":
                    moveScore = calculateWorstChildAverage(childNodes.get(moveKey), childEvaluationModifier);
                    break;
                default:
                    moveScore = calculateWorstChildAverage(childNodes.get(moveKey), childEvaluationModifier);
            }

            if (moveScore > minimaxScore) {
                minimaxScore = moveScore;
                if (this.depth == 0) {setRecommendation(moveKey);}
            }

            else if (moveScore < -10_000) {throw new Error("Move score less than base value. Try decreasing the penalty for losing a game.");}
        }

        return minimaxScore;
    }

    // Resets the node's information so it can be re-populated
    public void refreshValue() {
        this.totalChildren = 0;

        if (this.depth < maxDepth) {
            createChildBranches();
        }

        setStateValue(calculateValue());
        this.childNodes.clear();
    }

    public int compareTo(abstractNode otherNode)
    {
        if (this.nodeValue == otherNode.nodeValue)
            return 0;
        else if (this.nodeValue > otherNode.nodeValue)
            return 1;
        else
            return -1;
    }

    public abstract void populateLeaves(board boardPopulating, String movePopulating);
}
