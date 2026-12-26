import React from "react";

export const WoodblockOffset: React.FC<{
  children: React.ReactNode;
  isFill?: boolean;
  offsetX?: number;
  offsetY?: number;
}> = ({ children, isFill = true, offsetX = 4, offsetY = 4 }) => {
  if (!isFill) return <>{children}</>;
  return <g transform={`translate(${offsetX}, ${offsetY})`}>{children}</g>;
};
