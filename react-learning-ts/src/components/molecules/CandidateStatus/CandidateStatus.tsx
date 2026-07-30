import Chip from "../../atoms/Chip/Chip";
import { Candidate } from "../../../types/Candidate";

type CandidateStatusProps = {
  candidate: Candidate;
};

function CandidateStatus({ candidate }: CandidateStatusProps) {
  return (
    <>
      <div className="candidate-column">
        <Chip label={candidate.adverseAction} variant="warning" />
      </div>

      <div className="candidate-column">
        <Chip
          label={candidate.status}
          variant={candidate.status === "CLEAR" ? "success" : "warning"}
        />
      </div>
    </>
  );
}

export default CandidateStatus;