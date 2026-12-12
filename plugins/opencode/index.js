const communicationStylePrompt = __CLARITY_COMMUNICATION_STYLE__;
const communicationStyleTag = __CLARITY_COMMUNICATION_STYLE_TAG__;

function hasCommunicationStyle(text) {
  const start = text.indexOf(communicationStyleTag);
  return start !== -1 && text.indexOf('</clarity-communication-style>', start + communicationStyleTag.length) !== -1;
}

export const ClarityPlugin = async () => ({
  'experimental.chat.system.transform': async (_input, output) => {
    if (!output.system.some(hasCommunicationStyle)) {
      output.system.push(communicationStylePrompt);
    }
  },
});
