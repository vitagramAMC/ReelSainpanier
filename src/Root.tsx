import React from "react";
import { Composition } from "remotion";
import { Short, FPS, DUR_BIO, DUR_YT } from "./Short";
import { Reel, reelDuration, ReelProps } from "./Reel";
import v01 from "../data/reels/v01.json";

export const Root: React.FC = () => (
  <>
    <Composition id="ShortBio" component={Short} durationInFrames={Math.round(DUR_BIO * FPS)} fps={FPS} width={1080} height={1920}
      defaultProps={{ starts: [] as number[], showSafe: false, yt: false }} />
    <Composition id="ShortYT" component={Short} durationInFrames={Math.round(DUR_YT * FPS)} fps={FPS} width={1080} height={1920}
      defaultProps={{ starts: [] as number[], showSafe: false, yt: true }} />
    <Composition id="Reel" component={Reel as unknown as React.FC<Record<string, unknown>>} durationInFrames={1800} fps={FPS} width={1080} height={1920}
      defaultProps={v01 as unknown as Record<string, unknown>}
      calculateMetadata={({ props }) => ({ durationInFrames: Math.round(reelDuration(props as unknown as ReelProps) * FPS) })} />
  </>
);
