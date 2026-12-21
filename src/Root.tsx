import React from "react";
import { Composition } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "./videos/bridge/Bridge";
import { GimliShort, GIMLI_FRAMES } from "./videos/gimli/Gimli";
import { NobelShort, NOBEL_FRAMES } from "./videos/nobel/Nobel";
import { ClockShort, CLOCK_FRAMES } from "./videos/clock/Clock";
import { EiffelShort, EIFFEL_FRAMES } from "./videos/eiffel/Eiffel";
import { EmuShort, EMU_FRAMES } from "./videos/emu/Emu";
import { BunnyShort, BUNNY_FRAMES } from "./videos/bunny/Bunny";
import { PigShort, PIG_FRAMES } from "./videos/pig/Pig";
import { BearShort, BEAR_FRAMES } from "./videos/bear/Bear";
import { StinkShort, STINK_FRAMES } from "./videos/stink/Stink";
import { RatsShort, RATS_FRAMES } from "./videos/rats/Rats";
import { JetShort, JET_FRAMES } from "./videos/jet/Jet";
import { BatsShort, BATS_FRAMES } from "./videos/bats/Bats";
import { Avatar } from "./Avatar";
import { Banner } from "./Banner";

export const Root: React.FC = () => (
  <>
    <Composition id="BridgeShort" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="GimliShort" component={GimliShort} durationInFrames={GIMLI_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="NobelShort" component={NobelShort} durationInFrames={NOBEL_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="ClockShort" component={ClockShort} durationInFrames={CLOCK_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="EiffelShort" component={EiffelShort} durationInFrames={EIFFEL_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="EmuShort" component={EmuShort} durationInFrames={EMU_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="BunnyShort" component={BunnyShort} durationInFrames={BUNNY_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="PigShort" component={PigShort} durationInFrames={PIG_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="BearShort" component={BearShort} durationInFrames={BEAR_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="StinkShort" component={StinkShort} durationInFrames={STINK_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="RatsShort" component={RatsShort} durationInFrames={RATS_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="JetShort" component={JetShort} durationInFrames={JET_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="BatsShort" component={BatsShort} durationInFrames={BATS_FRAMES} fps={30} width={1080} height={1920} />
    <Composition id="Avatar" component={Avatar} durationInFrames={1} fps={30} width={1000} height={1000} />
    <Composition id="Banner" component={Banner} durationInFrames={1} fps={30} width={2560} height={1440} />
  </>
);
