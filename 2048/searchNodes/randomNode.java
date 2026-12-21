package searchNodes;

import gameClasses.board;

import java.util.ArrayList;

// This node represents a node with no game logic that simply makes random moves.
// This is only really useful as a kind of baseline to test against.

public class randomNode extends abstractNode {
    public void populateLeaves(board board, String string) {}

    public void createChildBranches() {
        childNodes.clear();
        
        if (getBoard().slideUpIsValid() == true) {
            childNodes.put("up", new ArrayList<abstractNode>());
        }

        if (getBoard().slideDownIsValid() == true) {
            childNodes.put("down", new ArrayList<abstractNode>());
        }

        if (getBoard().slideLeftIsValid() == true) {
            childNodes.put("left", new ArrayList<abstractNode>());
        }
        
        if (getBoard().slideRightIsValid() == true) {
            childNodes.put("right", new ArrayList<abstractNode>());
        }
    }

    public float calculateValue() {
        ArrayList<String> validMoves = new ArrayList<String>();
        
        for (String moveKey : childNodes.keySet()) {validMoves.add(moveKey);}

        int randomMoveIdx = (int) Math.random() * validMoves.size();
        String randomMove = validMoves.get(randomMoveIdx);
        setRecommendation(randomMove);

        return 0;
    }

    public void refreshValue() {
        this.totalChildren = 0;
        
        createChildBranches();

        calculateValue();
        
        this.childNodes.clear();
    }

    public String toString() {return "Random Node";}
}
