import "./CandidateLayout.css";

import CandidateCard from "../../organisms/CandidateCard/CandidateCard";
import Button from "../../atoms/Button/Button";
import { Candidate } from "../../../types/Candidate";

type CandidateLayoutProps = {
  candidate: Candidate;
  onPreAdverseAction: () => void;
};

function CandidateLayout({
  candidate,
  onPreAdverseAction,
}: CandidateLayoutProps) {
  return (
    <div className="candidate-layout">
      <CandidateCard candidate={candidate} />

      <div className="candidate-action">
        <Button
          label="Pre Adverse Action"
          variant="primary"
          onClick={onPreAdverseAction}
        />
      </div>
    </div>
  );
}

export default CandidateLayout;