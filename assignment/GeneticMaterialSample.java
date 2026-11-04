package designpatterns.assignment;

public class GeneticMaterialSample implements Sample {

    private String speciesName;
    private String sequencedData;

    public GeneticMaterialSample(
            String speciesName,
            String sequencedData) {

        this.speciesName = speciesName;
        this.sequencedData = sequencedData;
    }

    @Override
    public void displaySampleInfo() {
        System.out.println("Sample Type: Genetic Material");
        System.out.println("Species: " + speciesName);
        System.out.println("Sequenced Data: " + sequencedData);
    }

    @Override
    public void analyzeSequence() {
        System.out.println(
                "Analyzing DNA/RNA sequence from genetic material..."
        );
    }
}