

import gameClasses.board;
import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.breadthNode;

public class testSpace {
    private final int ADJACENT_INCREMENT_REWARD = 8;
    private final int ADJACENT_MERGABLE_REWARD = 2;
    private final int CORNER_TILE_REWARD = 500;
    private final int EMPTY_TILE_REWARD = 1;
    private final int GAME_OVER_PENALTY = -999;
    private final int MAX_TILE_SCALAR = 10;
    private final int[] params = new int[] {CORNER_TILE_REWARD, GAME_OVER_PENALTY, MAX_TILE_SCALAR, EMPTY_TILE_REWARD, ADJACENT_MERGABLE_REWARD, ADJACENT_INCREMENT_REWARD};

    public void main() {
        customHeuristic heuristic = new customHeuristic(params);
        
        board testingBoard = new board();
        testingBoard.createFreshState();

        int movesTaken = 0;
        while (testingBoard.gameIsOver() == false) {
            breadthNode rootNode = new breadthNode(testingBoard, 0, 3, heuristic);

            String recommendation = rootNode.getRecommendation();

            if (recommendation == null) {printBoard(testingBoard); throw new Error ("Recommendation is null");}
            if (recommendation.equals("")) {printBoard(testingBoard); throw new Error("Recommendation is none");}

            if (recommendation.equals("up")) {testingBoard.slideUp(true);}
            else if (recommendation.equals("down")) {testingBoard.slideDown(true);}
            else if (recommendation.equals("left")) {testingBoard.slideLeft(true);}
            else if (recommendation.equals("right")) {testingBoard.slideRight(true);}
            movesTaken++;

            if ((double) movesTaken % 5 == 0) {
                System.out.println("Moves taken: " + movesTaken + "(" + recommendation + ")");
                printBoard(testingBoard);
            }

            if (testingBoard.gameIsOver() == true && (double) movesTaken % 5 != 0) {
                System.out.println("Moves taken: " + movesTaken + " (" + recommendation + ")");
                printBoard(testingBoard);
            }
        }
    }

    public static void testSlides(board boardTesting) {
        System.out.println("Up: " + boardTesting.slideUpIsValid());
        System.out.println("Down: " + boardTesting.slideDownIsValid());
        System.out.println("Left: " + boardTesting.slideLeftIsValid());
        System.out.println("Right: " + boardTesting.slideRightIsValid() + "\n");
    }

    public static void printBoard(board boardPassing) {System.out.println(boardPassing);}
}
