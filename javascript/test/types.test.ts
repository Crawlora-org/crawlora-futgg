import { FUTGGClient } from "../src/index.js";

const client = new FUTGGClient({ apiKey: "test-key" });
void client.fc27Definitions({"ids": "sample"});
void client.request("futgg-fc27-definitions", {"ids": "sample"});
const streamResponse: Promise<Response> = client.request("futgg-fc27-definitions", {"ids": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("futgg-fc27-definitions", {"ids": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.fc27Definitions({"ids": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("futgg-fc27-definitions", {"ids": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("futgg-fc27-definitions", {"ids": "sample"}, { responseType: "text" });
void rawText;


void client.fc27CampaignSquads();
void client.request("futgg-fc27-campaign-squads");
// @ts-expect-error The selected operation requires its documented params.
void client.fc27Definitions();
