/** The web code of the studio's server side: pages move here from the app. The app shares
 * what they are drawn with, and has the translations they use. */
import Link from "next/link"
import { register } from "@workspace/plugin-sdk"
import {
  ClipboardCheckIcon,
  FolderTreeIcon,
  ListChecksIcon,
  PlusIcon,
} from "lucide-react"
import { useTranslation } from "react-i18next"

import { Button } from "@workspace/ui/components/button"

import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@workspace/ui/components/table"

import { StatusBadge } from "@workspace/studio-web/assets/badges"
import { FilesPage } from "@workspace/studio-web/files/files-page"
import { pageOptions } from "@workspace/studio-web/page-options"
import { Reviews } from "@workspace/studio-web/reviews/reviews"
import { Muted, PageTitle, Problem } from "@workspace/studio-web/ui"
import { RunProgress, elapsed } from "@workspace/studio-web/runs/progress"
import { currentLocale } from "@workspace/i18n"
import { runHref, useStudio } from "@workspace/studio-web/api"
import type { Run } from "@workspace/studio-web/types/runs"
import { parseServerTime } from "@workspace/app-shell/lib/time"

function RunsPage() {
  const { t } = useTranslation("studio")
  const { data, error } = useStudio<Run[]>("/runs?limit=200", 3000)
  return (
    <div className="flex flex-col gap-4">
      <PageTitle
        title={t("runsPage.title")}
        description={t("runsPage.description")}
      />
      <Button
        size="sm"
        className="self-start"
        render={<Link href="/runs/new/" />}
        nativeButton={false}
      >
        <PlusIcon data-icon="inline-start" /> {t("runsPage.new")}
      </Button>
      <Problem error={error} />
      {data?.length === 0 ? <Muted>{t("runsPage.empty")}</Muted> : null}
      {data?.length ? (
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>{t("runsPage.what")}</TableHead>
              <TableHead>{t("runsPage.status")}</TableHead>
              <TableHead>{t("runsPage.time")}</TableHead>
              <TableHead>{t("runsPage.created")}</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {data.map((run) => (
              <TableRow key={run.id}>
                <TableCell className="w-full max-w-0">
                  <Link
                    href={runHref(run.id)}
                    className="block truncate font-mono text-xs hover:underline"
                  >
                    {run.title}
                  </Link>
                </TableCell>
                <TableCell>
                  <div className="grid gap-1">
                    <StatusBadge status={run.status} />
                    <RunProgress run={run} />
                  </div>
                </TableCell>
                <TableCell>{elapsed(run)}</TableCell>
                <TableCell className="text-muted-foreground">
                  {parseServerTime(run.created_at).toLocaleString(
                    currentLocale()
                  )}
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      ) : null}
    </div>
  )
}

function Files() {
  const { t } = useTranslation("studio")
  return (
    <FilesPage
      roots={pageOptions().files.roots}
      description={t("filesPage.description")}
    />
  )
}

function ReviewsPage() {
  return <Reviews evidence={pageOptions().reviews.evidence} />
}

register("muse", (plugin) => {
  plugin.translations(
    // The menu entry and the page header.
    {
      "en": {
        "Files": "Files",
        "Reviews": "Reviews",
        "Runs": "Runs"
      },
      "cs": {
        "Files": "Soubory",
        "Reviews": "Recenze",
        "Runs": "Spuštění"
      },
      "de": {
        "Files": "Dateien",
        "Reviews": "Reviews",
        "Runs": "Läufe"
      },
      "es": {
        "Files": "Archivos",
        "Reviews": "Revisiones",
        "Runs": "Ejecuciones"
      },
      "fr": {
        "Files": "Fichiers",
        "Reviews": "Relectures",
        "Runs": "Exécutions"
      },
      "hi": {
        "Files": "फाइलें",
        "Reviews": "रिव्यू",
        "Runs": "रन"
      },
      "id": {
        "Files": "Berkas",
        "Reviews": "Tinjauan",
        "Runs": "Jalankan"
      },
      "it": {
        "Files": "File",
        "Reviews": "Recensioni",
        "Runs": "Esecuzioni"
      },
      "ja": {
        "Files": "ファイル",
        "Reviews": "レビュー",
        "Runs": "実行"
      },
      "ko": {
        "Files": "파일",
        "Reviews": "리뷰",
        "Runs": "실행"
      },
      "nl": {
        "Files": "Bestanden",
        "Reviews": "Beoordelingen",
        "Runs": "Uitvoeringen"
      },
      "pl": {
        "Files": "Pliki",
        "Reviews": "Recenzje",
        "Runs": "Uruchomienia"
      },
      "pt-BR": {
        "Files": "Arquivos",
        "Reviews": "Avaliações",
        "Runs": "Execuções"
      },
      "pt-PT": {
        "Files": "Ficheiros",
        "Reviews": "Revisões",
        "Runs": "Execuções"
      },
      "ro": {
        "Files": "Fișiere",
        "Reviews": "Recenzii",
        "Runs": "Rulări"
      },
      "ru": {
        "Files": "Файлы",
        "Reviews": "Рецензии",
        "Runs": "Запуски"
      },
      "sv": {
        "Files": "Filer",
        "Reviews": "Granskningar",
        "Runs": "Körningar"
      },
      "tr": {
        "Files": "Dosyalar",
        "Reviews": "İncelemeler",
        "Runs": "Çalıştırmalar"
      },
      "uk": {
        "Files": "Файли",
        "Reviews": "Рецензії",
        "Runs": "Запуски"
      },
      "vi": {
        "Files": "Tập tin",
        "Reviews": "Xem xét",
        "Runs": "Chạy"
      },
      "zh-CN": {
        "Files": "文件",
        "Reviews": "评审",
        "Runs": "运行"
      },
      "zh-TW": {
        "Files": "檔案",
        "Reviews": "評審",
        "Runs": "執行"
      }
    }
  )
  plugin.replace("/files/", Files)
  plugin.menu({
    path: "/files/",
    title: "Files",
    icon: FolderTreeIcon,
    area: "assets",
    adminOnly: true,
  })
  plugin.replace("/reviews/", ReviewsPage)
  plugin.menu({
    path: "/reviews/",
    title: "Reviews",
    icon: ClipboardCheckIcon,
    area: "activity",
    adminOnly: true,
  })
  plugin.replace("/runs/", RunsPage)
  plugin.menu({
    path: "/runs/",
    title: "Runs",
    icon: ListChecksIcon,
    area: "activity",
    adminOnly: true,
  })
})
