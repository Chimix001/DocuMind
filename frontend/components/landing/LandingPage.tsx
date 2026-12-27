"use client";

import Link from "next/link";
import { MotionConfig, motion } from "motion/react";

const CONTAINER = "max-w-[1200px] mx-auto px-5 sm:px-6";

const fadeUp = {
  initial: { y: 12 },
  whileInView: { y: 0 },
  viewport: { once: true, amount: 0.12 },
  transition: { duration: 0.4, ease: [0.22, 1, 0.36, 1] as const },
};

export default function LandingPage() {
  return (
    <MotionConfig reducedMotion="user">
      <div className="relative min-h-screen bg-[#0B0B0C] text-[#F5F5F4] font-sans overflow-x-hidden selection:bg-[#FF6A00] selection:text-[#0B0B0C]">
        {/* Cinematic ambient background */}
        <div
          aria-hidden="true"
          className="pointer-events-none fixed inset-0 z-0 overflow-hidden"
        >
          <div
            className="absolute inset-0"
            style={{
              background:
                "radial-gradient(ellipse 70% 45% at 50% -5%, rgba(255, 255, 255, 0.045), transparent 70%), radial-gradient(ellipse 50% 40% at 85% 90%, rgba(255, 255, 255, 0.025), transparent 70%)",
            }}
          />
          <div
            className="absolute inset-0 opacity-35"
            style={{
              backgroundImage:
                "radial-gradient(rgba(255,255,255,0.08) 1px, transparent 1px)",
              backgroundSize: "32px 32px",
              maskImage:
                "radial-gradient(ellipse 80% 70% at 50% 35%, black 15%, transparent 80%)",
              WebkitMaskImage:
                "radial-gradient(ellipse 80% 70% at 50% 35%, black 15%, transparent 80%)",
            }}
          />
        </div>
        {/* Floating rounded nav */}
        <header className="fixed top-0 left-0 right-0 z-40 pt-4 pointer-events-none">
          <div className={CONTAINER}>
            <nav
              aria-label="Primary"
              className="pointer-events-auto flex items-center justify-between gap-3 rounded-full bg-[#151517]/80 backdrop-blur-md border border-[#2A2A2E] px-4 py-2.5 sm:px-5"
            >
              <Link
                href="/"
                className="flex items-center gap-2.5 text-[#F5F5F4] font-semibold tracking-tight text-base shrink-0"
              >
                <span className="inline-flex h-6 w-6 items-center justify-center rounded-md bg-[#FF6A00] text-[#0B0B0C] text-xs font-bold">
                  D
                </span>
                <span>DocMind</span>
              </Link>

              <div className="flex items-center gap-3 sm:gap-6 text-xs sm:text-sm">
                <a
                  href="#how-it-works"
                  className="hidden sm:inline-block text-[#A1A1AA] hover:text-[#F5F5F4] transition-colors whitespace-nowrap"
                >
                  How it works
                </a>
                <a
                  href="#features"
                  className="hidden sm:inline-block text-[#A1A1AA] hover:text-[#F5F5F4] transition-colors whitespace-nowrap"
                >
                  Features
                </a>
                <Link
                  href="/chat"
                  className="rounded-full bg-[#FF6A00] hover:bg-[#FF8124] text-[#0B0B0C] font-semibold px-3.5 py-1.5 sm:px-4 transition-colors whitespace-nowrap"
                >
                  Open workspace
                </Link>
              </div>
            </nav>
          </div>
        </header>

        {/* Hero */}
        <section className="relative pt-32 pb-24 md:pt-44 md:pb-36">
          <div className={`${CONTAINER} relative`}>
            <div className="grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
              {/* Hero copy */}
              <div className="lg:col-span-6 text-center lg:text-left">
                <h1 className="text-4xl sm:text-5xl md:text-[56px] font-bold tracking-[-0.03em] leading-[1.08] text-[#F5F5F4]">
                  Ask your documents.
                  <br />
                  <span className="text-[#FF6A00]">Get cited answers.</span>
                </h1>
                <p className="mt-5 text-base sm:text-lg text-[#A1A1AA] leading-relaxed max-w-xl mx-auto lg:mx-0">
                  Upload PDFs, Word files, or plain text and ask questions in a
                  clean workspace.
                </p>
                <div className="mt-7 flex flex-wrap items-center justify-center lg:justify-start gap-3">
                  <Link
                    href="/chat"
                    className="rounded-lg bg-[#FF6A00] hover:bg-[#FF8124] text-[#0B0B0C] font-semibold px-5 py-2.5 text-sm sm:text-base transition-colors"
                  >
                    Open workspace
                  </Link>
                  <a
                    href="#how-it-works"
                    className="rounded-lg border border-[#2A2A2E] bg-[#151517]/70 hover:bg-[#1D1D20] text-[#F5F5F4] font-medium px-5 py-2.5 text-sm sm:text-base transition-colors"
                  >
                    See how it works
                  </a>
                </div>
              </div>

              {/* Layered 3D-style DocMind illustration */}
              <div className="lg:col-span-6 flex items-center justify-center">
                <div className="relative w-full max-w-[440px] h-[300px] sm:h-[330px] flex items-center justify-center">
                  {/* Left floating card */}
                  <motion.div
                    animate={{ y: [0, -6, 0] }}
                    transition={{ duration: 4.5, repeat: Infinity, ease: "easeInOut" }}
                    className="absolute left-0 sm:left-2 top-8 -rotate-6 rounded-2xl border-2 border-[#2A2A2E] bg-[#1D1D20] p-3.5 shadow-xl w-32 sm:w-36"
                  >
                    <div className="flex items-center gap-1.5 mb-2">
                      <span className="h-2 w-2 rounded-full bg-[#FF6A00]" />
                      <span className="text-[10px] font-semibold uppercase tracking-wider text-[#A1A1AA]">
                        Files
                      </span>
                    </div>
                    <div className="space-y-1.5">
                      <div className="rounded bg-[#151517] px-2 py-1 text-[10px] font-medium text-[#F5F5F4]">
                        Report.pdf
                      </div>
                      <div className="rounded bg-[#151517] px-2 py-1 text-[10px] text-[#A1A1AA]">
                        Contract.docx
                      </div>
                    </div>
                  </motion.div>

                  {/* Right floating card */}
                  <motion.div
                    animate={{ y: [0, 6, 0] }}
                    transition={{ duration: 5, repeat: Infinity, ease: "easeInOut" }}
                    className="absolute right-0 sm:right-2 top-10 rotate-6 rounded-2xl border-2 border-[#2A2A2E] bg-[#1D1D20] p-3.5 shadow-xl w-32 sm:w-36"
                  >
                    <span className="inline-block rounded-full bg-[#FF6A00]/15 px-2 py-0.5 text-[10px] font-semibold text-[#FF6A00] mb-2">
                      Source · p. 4
                    </span>
                    <div className="space-y-1.5">
                      <div className="h-2 w-full rounded bg-[#2A2A2E]" />
                      <div className="h-2 w-4/5 rounded bg-[#FF6A00]/40" />
                      <div className="h-2 w-3/5 rounded bg-[#2A2A2E]" />
                    </div>
                  </motion.div>

                  {/* Central document & answer card */}
                  <div className="relative z-10 w-56 sm:w-64 rounded-2xl border-2 border-[#2A2A2E] bg-[#151517] p-5 shadow-2xl">
                    <div className="flex items-center justify-between border-b border-[#2A2A2E] pb-3 mb-3">
                      <div className="flex items-center gap-2">
                        <span className="inline-flex h-5 w-5 items-center justify-center rounded bg-[#FF6A00] text-[#0B0B0C] text-[10px] font-bold">
                          D
                        </span>
                        <span className="text-xs font-semibold text-[#F5F5F4]">
                          DocMind
                        </span>
                      </div>
                      <span className="h-2 w-2 rounded-full bg-[#FF6A00]" />
                    </div>

                    <div className="space-y-2.5">
                      <div className="rounded-lg bg-[#1D1D20] border border-[#2A2A2E] px-3 py-2 text-[11px] text-[#F5F5F4]">
                        What is the notice period?
                      </div>
                      <div className="rounded-lg bg-[#0B0B0C]/60 border border-[#2A2A2E] border-l-2 border-l-[#FF6A00] px-3 py-2 text-[11px] text-[#A1A1AA]">
                        <span className="text-[#F5F5F4] font-medium">
                          30 days&apos; written notice
                        </span>{" "}
                        before cycle end.
                      </div>
                    </div>
                  </div>

                  {/* Orange 3D-style cursor badge */}
                  <motion.div
                    animate={{ scale: [1, 1.06, 1] }}
                    transition={{ duration: 2.6, repeat: Infinity, ease: "easeInOut" }}
                    className="absolute right-6 sm:right-10 bottom-4 z-20 flex items-center"
                  >
                    <div className="relative flex h-12 w-12 items-center justify-center rounded-xl bg-[#FF6A00] shadow-lg rotate-3 border-2 border-[#FF8124]">
                      <svg
                        viewBox="0 0 24 24"
                        fill="none"
                        className="h-6 w-6 text-[#F5F5F4]"
                        aria-hidden="true"
                      >
                        <path
                          d="M5 3l14 7-6 2-2 6-6-15z"
                          fill="currentColor"
                        />
                      </svg>
                    </div>
                  </motion.div>
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* How it works */}
        <section id="how-it-works" className="py-16 md:py-24 scroll-mt-24">
          <div className={CONTAINER}>
            <motion.div {...fadeUp} className="max-w-xl">
              <h2 className="text-2xl sm:text-3xl font-bold tracking-[-0.02em] text-[#F5F5F4]">
                How it works
              </h2>
              <p className="mt-2 text-sm sm:text-base text-[#A1A1AA]">
                Three steps from raw files to cited answers.
              </p>
            </motion.div>

            <div className="relative mt-12">
              {/* Horizontal connector line on desktop */}
              <div
                aria-hidden="true"
                className="hidden md:block absolute left-0 right-0 top-[76px] h-px bg-[#2A2A2E]"
              />

              <div className="grid grid-cols-1 md:grid-cols-3 gap-10 md:gap-8">
                {[
                  {
                    num: "01",
                    title: "Upload your files",
                    desc: "Drop PDF, DOCX, or TXT files into your workspace.",
                  },
                  {
                    num: "02",
                    title: "Ask a question",
                    desc: "Query across your documents in plain English.",
                  },
                  {
                    num: "03",
                    title: "Inspect the source",
                    desc: "Verify every answer against the highlighted passage.",
                  },
                ].map((step, i) => (
                  <motion.div
                    key={step.num}
                    {...fadeUp}
                    className="relative flex flex-col items-center text-center"
                  >
                    <span className="text-4xl sm:text-5xl font-bold tracking-tight text-[#F5F5F4]">
                      {step.num}
                    </span>
                    <div className="relative z-10 my-5 flex h-9 w-9 items-center justify-center rounded-full border border-[#2A2A2E] bg-[#151517]">
                      <motion.span
                        animate={{ scale: [1, 1.25, 1] }}
                        transition={{
                          duration: 2.4,
                          repeat: Infinity,
                          delay: i * 0.4,
                          ease: "easeInOut",
                        }}
                        className="h-2.5 w-2.5 rounded-full bg-[#FF6A00]"
                      />
                    </div>
                    <h3 className="text-base sm:text-lg font-semibold tracking-tight text-[#F5F5F4]">
                      {step.title}
                    </h3>
                    <p className="mt-1.5 text-sm text-[#A1A1AA] max-w-xs">
                      {step.desc}
                    </p>
                  </motion.div>
                ))}
              </div>
            </div>
          </div>
        </section>

        {/* Features: asymmetric bento grid */}
        <section id="features" className="py-16 md:py-24 scroll-mt-24">
          <div className={CONTAINER}>
            <motion.div {...fadeUp} className="max-w-xl">
              <h2 className="text-2xl sm:text-3xl font-bold tracking-[-0.02em] text-[#F5F5F4]">
                Features
              </h2>
              <p className="mt-2 text-sm sm:text-base text-[#A1A1AA]">
                Built around verifiable answers and simple document control.
              </p>
            </motion.div>

            <div className="mt-10 grid grid-cols-1 md:grid-cols-2 gap-5">
              {/* Left column: tall card + short card */}
              <div className="flex flex-col gap-5">
                <motion.div
                  {...fadeUp}
                  className="rounded-2xl border border-[#2A2A2E] bg-[#151517] p-6 sm:p-8 min-h-[220px] md:min-h-[260px] flex flex-col justify-between transition-transform duration-200 hover:-translate-y-1"
                >
                  <h3 className="text-xl sm:text-2xl font-bold tracking-tight text-[#F5F5F4]">
                    Source information
                  </h3>
                  <p className="text-sm text-[#A1A1AA]">
                    Every answer links directly to the exact document and
                    passage it came from.
                  </p>
                </motion.div>

                <motion.div
                  {...fadeUp}
                  className="rounded-2xl border border-[#2A2A2E] bg-[#151517] p-6 sm:p-8 min-h-[160px] flex flex-col justify-between transition-transform duration-200 hover:-translate-y-1"
                >
                  <h3 className="text-xl sm:text-2xl font-bold tracking-tight text-[#F5F5F4]">
                    Follow-up questions
                  </h3>
                  <p className="text-sm text-[#A1A1AA]">
                    Ask follow-up questions without repeating your earlier
                    context.
                  </p>
                </motion.div>
              </div>

              {/* Right column: short card + tall card */}
              <div className="flex flex-col gap-5">
                <motion.div
                  {...fadeUp}
                  className="rounded-2xl border border-[#2A2A2E] bg-[#151517] p-6 sm:p-8 min-h-[160px] flex flex-col justify-between transition-transform duration-200 hover:-translate-y-1"
                >
                  <h3 className="text-xl sm:text-2xl font-bold tracking-tight text-[#F5F5F4]">
                    PDF, DOCX &amp; TXT uploads
                  </h3>
                  <p className="text-sm text-[#A1A1AA]">
                    Upload PDF, DOCX, and TXT files straight into your
                    workspace.
                  </p>
                </motion.div>

                <motion.div
                  {...fadeUp}
                  className="rounded-2xl border border-[#2A2A2E] bg-[#151517] p-6 sm:p-8 min-h-[220px] md:min-h-[260px] flex flex-col justify-between transition-transform duration-200 hover:-translate-y-1"
                >
                  <h3 className="text-xl sm:text-2xl font-bold tracking-tight text-[#F5F5F4]">
                    Document management
                  </h3>
                  <p className="text-sm text-[#A1A1AA]">
                    Add, review, and remove documents in your active session.
                  </p>
                </motion.div>
              </div>
            </div>
          </div>
        </section>

        {/* Closing CTA */}
        <section className="py-16 md:py-24 overflow-hidden">
          <div className={CONTAINER}>
            <motion.div
              {...fadeUp}
              className="relative flex flex-col items-center justify-center py-20 sm:py-28 text-center"
            >
              {/* Concentric rings + radial orange glow */}
              <motion.div
                aria-hidden="true"
                animate={{ scale: [1, 1.03, 1] }}
                transition={{ duration: 6, repeat: Infinity, ease: "easeInOut" }}
                className="pointer-events-none absolute inset-0 flex items-center justify-center"
              >
                <div
                  className="h-[340px] w-[340px] sm:h-[440px] sm:w-[440px] rounded-full"
                  style={{
                    background:
                      "radial-gradient(circle, rgba(255, 106, 0, 0.2) 0%, rgba(255, 106, 0, 0.05) 45%, transparent 72%)",
                  }}
                />
                <div className="absolute h-[280px] w-[280px] sm:h-[360px] sm:w-[360px] rounded-full border border-[#FF6A00]/25" />
                <div className="absolute h-[380px] w-[380px] sm:h-[480px] sm:w-[480px] rounded-full border border-[#FF6A00]/15" />
                <div className="absolute h-[480px] w-[480px] sm:h-[600px] sm:w-[600px] rounded-full border border-[#2A2A2E]/60" />
              </motion.div>

              <div className="relative z-10 max-w-md mx-auto px-4">
                <span className="inline-flex items-center gap-2 rounded-full border border-[#2A2A2E] bg-[#151517]/80 px-3 py-1 text-xs text-[#A1A1AA]">
                  <span className="h-1.5 w-1.5 rounded-full bg-[#FF6A00]" />
                  Get started
                </span>
                <h2 className="mt-5 text-3xl sm:text-4xl font-bold tracking-[-0.02em] leading-[1.12] text-[#F5F5F4]">
                  Ready to query{" "}
                  <span className="text-[#FF6A00]">your</span>
                  <br />
                  documents?
                </h2>
                <p className="mt-3 text-sm sm:text-base text-[#A1A1AA]">
                  Open the DocMind workspace, upload a file, and start asking
                  questions.
                </p>
                <div className="mt-7">
                  <Link
                    href="/chat"
                    className="inline-flex items-center gap-2 rounded-full bg-[#FF6A00] hover:bg-[#FF8124] text-[#0B0B0C] font-semibold px-6 py-3 text-sm sm:text-base transition-colors shadow-[0_0_24px_rgba(255,106,0,0.35)]"
                  >
                    <span>Open workspace</span>
                    <span aria-hidden="true">&rarr;</span>
                  </Link>
                </div>
              </div>
            </motion.div>
          </div>
        </section>

        {/* Compact footer */}
        <footer className="py-8">
          <div
            className={`${CONTAINER} flex flex-col sm:flex-row items-center justify-between gap-4 text-xs sm:text-sm text-[#A1A1AA]`}
          >
            <span className="font-semibold text-[#F5F5F4]">DocMind</span>
            <div className="flex items-center gap-6">
              <a
                href="#how-it-works"
                className="hover:text-[#F5F5F4] transition-colors"
              >
                How it works
              </a>
              <a
                href="#features"
                className="hover:text-[#F5F5F4] transition-colors"
              >
                Features
              </a>
              <Link
                href="/chat"
                className="hover:text-[#F5F5F4] transition-colors"
              >
                Open workspace
              </Link>
            </div>
          </div>
        </footer>
      </div>
    </MotionConfig>
  );
}
