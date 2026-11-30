import React from "react";
import { Composition } from "remotion";
import { Short, FPS, DUR_BIO, DUR_YT } from "./Short";

export const Root: React.FC = () => (
  <>
    <Composition id="ShortBio" component={Short} durationInFrames={Math.round(DUR_BIO * FPS)} fps={FPS} width={1080} height={1920}
      defaultProps={{ starts: [] as number[], showSafe: false, yt: false }} />
    <Composition id="ShortYT" component={Short} durationInFrames={Math.round(DUR_YT * FPS)} fps={FPS} width={1080} height={1920}
      defaultProps={{ starts: [] as number[], showSafe: false, yt: true }} />
  </>
);
