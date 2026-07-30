import "./CandidateCard.css";

import CandidateInfo from "../../molecules/CandidateInfo/CandidateInfo";
import CandidateStatus from "../../molecules/CandidateStatus/CandidateStatus";

import { Candidate } from "../../../types/Candidate";

type CandidateCardProps = {
  candidate: Candidate;
};

function CandidateCard({ candidate }: CandidateCardProps) {
  return (
    <div className="candidate-card">
      <CandidateInfo candidate={candidate} />
      <CandidateStatus candidate={candidate} />
    </div>
  );
}

export default CandidateCard;