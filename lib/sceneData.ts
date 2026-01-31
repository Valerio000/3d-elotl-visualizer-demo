
export type ScenePoint = {
    id: string
    text_indigenous: string
    text_spanish: string
    language: string
    dialect: string
    source: string
    position: {
      x: number
      y: number
      z: number
    }
  }
  
import rawData from '../data/scene-mock.json'

export function getSceneData(limit?: number): ScenePoint[] {
  const all = rawData as ScenePoint[]

  if (limit !== undefined && limit > 0) {
    return all.slice(0, limit)
  }

  return all
}

export function getRandomNeighbor(id: string): ScenePoint | null {
    const all = getSceneData()
  
    if (all.length <= 1) {
      return null
    }
  
    const candidates = all.filter((point) => point.id !== id)
  
    if (candidates.length === 0) {
      return null
    }
  
    const index = Math.floor(Math.random() * candidates.length)
    return candidates[index]
  }
  