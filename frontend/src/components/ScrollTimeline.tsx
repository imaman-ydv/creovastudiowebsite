import { motion, useReducedMotion, useScroll, useSpring, useTransform } from 'framer-motion';
import { useRef } from 'react';

export type ProcessStep = { title: string; description: string };

export function ScrollTimeline({ steps }: { steps: ProcessStep[] }) {
  const timelineRef = useRef<HTMLDivElement>(null);
  const reduceMotion = useReducedMotion();
  const { scrollYProgress } = useScroll({ target: timelineRef, offset: ['start 70%', 'end 40%'] });
  const scaleY = useTransform(useSpring(scrollYProgress, { stiffness: 100, damping: 28, restDelta: 0.001 }), [0, 1], [0, 1]);

  return <div className="process-timeline" ref={timelineRef}>
    <span className="process-timeline-track" aria-hidden="true" />
    <motion.span className="process-timeline-progress" aria-hidden="true" style={{ scaleY: reduceMotion ? 1 : scaleY }} />
    <ol>{steps.map((step, index) => <li className="process-step" key={`${index}-${step.title}`}>
      <span className="process-step-marker" aria-hidden="true" />
      <motion.article initial={reduceMotion ? false : { opacity: 0, y: 14 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true, amount: 0.25 }} transition={{ duration: 0.45, delay: Math.min(index * 0.07, 0.2) }}>
        <span className="process-step-number">{String(index + 1).padStart(2, '0')}</span>
        <h2>{step.title}</h2>
        <p>{step.description}</p>
      </motion.article>
    </li>)}</ol>
  </div>;
}
