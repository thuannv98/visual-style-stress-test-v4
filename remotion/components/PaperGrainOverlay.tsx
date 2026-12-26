import React from "react";

export const PaperGrainOverlay: React.FC = () => {
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        pointerEvents: "none",
        opacity: 0.08,
        backgroundImage: `radial-gradient(#231F20 1px, transparent 0)`,
        backgroundSize: "16px 16px",
      }}
    />
  );
};
