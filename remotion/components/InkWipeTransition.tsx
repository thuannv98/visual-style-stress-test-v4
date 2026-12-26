import React from "react";
import { useCurrentFrame, interpolate, Easing } from "remotion";

export const InkWipeTransition: React.FC<{
  children: React.ReactNode;
  durationInFrames?: number;
}> = ({ children, durationInFrames = 24 }) => {
  const frame = useCurrentFrame();
  const progress = interpolate(frame, [0, durationInFrames], [0, 100], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.bezier(0.42, 0, 0.58, 1),
  });

  return (
    <div
      style={{
        position: "relative",
        width: 1920,
        height: 1080,
        overflow: "hidden",
      }}
    >
      {children}
      {progress < 100 && (
        <div
          style={{
            position: "absolute",
            top: 0,
            right: 0,
            width: `${100 - progress}%`,
            height: "100%",
            backgroundColor: "#EFE6D2",
            borderLeft: "8px solid #231F20",
          }}
        />
      )}
    </div>
  );
};
