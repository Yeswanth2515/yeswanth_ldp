import Text from "../../atoms/Text/Text";
import { Candidate } from "../../../types/Candidate";

type CandidateInfoProps = {
  candidate: Candidate;
};

function CandidateInfo({ candidate }: CandidateInfoProps) {
  return (
    <>
      <div className="candidate-column">
        <Text text={candidate.name} variant="primary" />
      </div>

      <div className="candidate-column">
        <Text text={candidate.location} />
      </div>

      <div className="candidate-column">
        <Text text={candidate.date} />
      </div>
    </>
  );
}

export default CandidateInfo;