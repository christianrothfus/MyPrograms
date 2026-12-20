import gameClasses.board;
import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.depthNode;
import searchNodes.pruningNode;
import searchNodes.randomNode;
import testingFiles.heuristicTester;

public class testSpace {
    private final int ADJACENT_INCREMENT_REWARD = 4;
    private final int ADJACENT_MERGABLE_REWARD = 2;
    private final int CORNER_TILE_REWARD = 0;
    private final int EMPTY_TILE_REWARD = 2;
    private final int GAME_OVER_PENALTY = -999;
    private final int MAX_TILE_SCALAR = 0;
    private final int[] params = new int[] {CORNER_TILE_REWARD, GAME_OVER_PENALTY, MAX_TILE_SCALAR, EMPTY_TILE_REWARD, ADJACENT_MERGABLE_REWARD, ADJACENT_INCREMENT_REWARD};

    public void main() {
        customHeuristic heuristic = new customHeuristic(params);
        randomNode randomNode = new randomNode();
        depthNode depthNode = new depthNode(0, 3, heuristic);
        pruningNode pruningNode = new pruningNode(0, 3, heuristic);
        
        heuristicTester randomTester = new heuristicTester(heuristic, randomNode);
        heuristicTester depthTester = new heuristicTester(heuristic, depthNode);
        heuristicTester pruningTester = new heuristicTester(heuristic, pruningNode);

        randomTester.fullGameTest(100);
        pruningTester.fullGameTest(10);
        depthTester.fullGameTest(10);
    }

    public static void testSlides(board boardTesting) {
        System.out.println("Up: " + boardTesting.slideUpIsValid());
        System.out.println("Down: " + boardTesting.slideDownIsValid());
        System.out.println("Left: " + boardTesting.slideLeftIsValid());
        System.out.println("Right: " + boardTesting.slideRightIsValid() + "\n");
    }

    public static void printBoard(board boardPassing) {System.out.println(boardPassing);}
}
