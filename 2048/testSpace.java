import gameClasses.board;
import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.depthNode;
import searchNodes.pruningNode;
import testingFiles.heuristicTester;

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
        depthNode depthNode = new depthNode(0, 3, heuristic);
        pruningNode pruningNode = new pruningNode(0, 3, heuristic);
        
        heuristicTester depthTester = new heuristicTester(heuristic, depthNode);
        heuristicTester pruningTester = new heuristicTester(heuristic, pruningNode);
        depthTester.testHeuristic(10);
        pruningTester.testHeuristic(10);
    }

    public static void testSlides(board boardTesting) {
        System.out.println("Up: " + boardTesting.slideUpIsValid());
        System.out.println("Down: " + boardTesting.slideDownIsValid());
        System.out.println("Left: " + boardTesting.slideLeftIsValid());
        System.out.println("Right: " + boardTesting.slideRightIsValid() + "\n");
    }

    public static void printBoard(board boardPassing) {System.out.println(boardPassing);}
}
