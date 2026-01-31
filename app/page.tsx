'use client'

import { useState } from 'react'
import {
  getSceneData,
  getRandomNeighbor,
  type ScenePoint,
} from '../lib/sceneData'


export default function HomePage() {
  const initialPoints = getSceneData()
  const [points] = useState<ScenePoint[]>(initialPoints)
  const [selected, setSelected] = useState<ScenePoint | null>(
    points.length > 0 ? points[0] : null,
  )

  const handleSelect = (point: ScenePoint) => {
    setSelected(point)
  }

  const handleSurprise = () => {
    if (!selected) return
    const neighbor = getRandomNeighbor(selected.id)
    if (neighbor) {
      setSelected(neighbor)
    }
  }

  return (
    <main
      style={{
        minHeight: '100vh',
        display: 'flex',
        flexDirection: 'column',
        backgroundColor: '#050816',
        color: '#f9fafb',
        padding: '2rem',
      }}
    >
      {/* Header */}
      <section
        style={{
          textAlign: 'center',
          marginBottom: '2rem',
        }}
      >
        <h1 style={{ fontSize: '2.5rem', marginBottom: '1rem' }}>
          Elotl Semantic Explorer
        </h1>
        <p style={{ fontSize: '1.1rem', maxWidth: '40rem', margin: '0 auto' }}>
          3D visualization of Nahuatl, Otomi, and Mixtec sentence corpora for
          Indigenous language exploration.
        </p>
      </section>

      {/* Two-column layout: list + detail */}
      <section
        style={{
          display: 'flex',
          gap: '2rem',
          flex: 1,
          minHeight: 0,
        }}
      >
        {/* Left: list of sentences */}
        <div
          style={{
            flex: 1,
            overflowY: 'auto',
            borderRight: '1px solid #1f2933',
            paddingRight: '1rem',
          }}
        >
          <h2 style={{ marginBottom: '0.75rem', fontSize: '1.1rem' }}>
            Sentences
          </h2>
          {points.length === 0 ? (
            <p style={{ fontSize: '0.9rem', opacity: 0.8 }}>
              No sentences loaded yet. Fill <code>data/scene-mock.json</code>{' '}
              with Axolotl examples.
            </p>
          ) : (
            <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
              {points.map((point) => (
                <li
                  key={point.id}
                  style={{
                    marginBottom: '0.75rem',
                    cursor: 'pointer',
                    padding: '0.5rem',
                    borderRadius: '0.25rem',
                    backgroundColor:
                      selected && selected.id === point.id
                        ? '#111827'
                        : 'transparent',
                  }}
                  onClick={() => handleSelect(point)}
                >
                  <div style={{ fontSize: '0.9rem' }}>
                    {point.text_indigenous}
                  </div>
                  <div
                    style={{
                      fontSize: '0.8rem',
                      opacity: 0.8,
                    }}
                  >
                    {point.text_spanish}
                  </div>
                  <div
                    style={{
                      fontSize: '0.7rem',
                      opacity: 0.7,
                      marginTop: '0.25rem',
                    }}
                  >
                    {point.language} · {point.dialect} · {point.source}
                  </div>
                </li>
              ))}
            </ul>
          )}
        </div>

        {/* Right: detail + Surprise Me */}
        <div
          style={{
            width: '30%',
            minWidth: '260px',
          }}
        >
          <h2 style={{ marginBottom: '0.75rem', fontSize: '1.1rem' }}>
            Selected sentence
          </h2>

          {selected ? (
            <>
              <p
                style={{
                  fontSize: '1rem',
                  marginBottom: '0.5rem',
                }}
              >
                {selected.text_indigenous}
              </p>
              <p
                style={{
                  fontSize: '0.95rem',
                  opacity: 0.9,
                  marginBottom: '0.75rem',
                }}
              >
                {selected.text_spanish}
              </p>
              <p
                style={{
                  fontSize: '0.8rem',
                  opacity: 0.75,
                  marginBottom: '1rem',
                }}
              >
                {selected.language} · {selected.dialect} · {selected.source}
              </p>

              <button
                type="button"
                onClick={handleSurprise}
                style={{
                  padding: '0.5rem 1rem',
                  borderRadius: '9999px',
                  border: '1px solid #4b5563',
                  backgroundColor: '#111827',
                  color: '#f9fafb',
                  cursor: 'pointer',
                  fontSize: '0.9rem',
                }}
              >
                Surprise me
              </button>
            </>
          ) : (
            <p style={{ fontSize: '0.9rem', opacity: 0.8 }}>
              Select a sentence from the list to see details here.
            </p>
          )}
        </div>
      </section>
    </main>
  )
}
