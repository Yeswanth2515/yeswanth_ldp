package designpatterns.assignment;

public class TissueSample implements Sample {

    private String speciesName;
    private String sequencedData;

    public TissueSample(String speciesName, String sequencedData) {
        this.speciesName = speciesName;
        this.sequencedData = sequencedData;
    }

    @Override
    public void displaySampleInfo() {
        System.out.println("Sample Type: Tissue");
        System.out.println("Species: " + speciesName);
        System.out.println("Sequenced Data: " + sequencedData);
    }

    @Override
    public void analyzeSequence() {
        System.out.println(
                "Analyzing DNA/RNA sequence from tissue sample..."
        );
    }
}