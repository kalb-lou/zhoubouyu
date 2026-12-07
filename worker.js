const params = new URLSearchParams(self.location.search)
const scriptName = params.get("script") || "./zhoubouyu-4397dc834bb01e09.js"
const wasmName = "./zhoubouyu-a6b9d44786da2c35_bg.wasm"

try {
  const zhoubouyuModule = await import(scriptName)
  await zhoubouyuModule.default(wasmName)
} catch (e) {
  console.error("worker failed to initialize:", e)
  throw e
}
