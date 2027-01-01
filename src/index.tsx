/** The web code of the studio's server side: pages move here from the app. The app shares
 * what they are drawn with, and has the translations they use. */
import Link from "next/link"
import { register } from "@workspace/plugin-sdk"
import { ListChecksIcon, PlusIcon } from "lucide-react"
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

register("muse", (plugin) => {
  plugin.translations(
    // The menu entry and the page header.
    {
      "en": {
        "Runs": "Runs"
      },
      "cs": {
        "Runs": "Spuštění"
      },
      "de": {
        "Runs": "Läufe"
      },
      "es": {
        "Runs": "Ejecuciones"
      },
      "fr": {
        "Runs": "Exécutions"
      },
      "hi": {
        "Runs": "रन"
      },
      "id": {
        "Runs": "Jalankan"
      },
      "it": {
        "Runs": "Esecuzioni"
      },
      "ja": {
        "Runs": "実行"
      },
      "ko": {
        "Runs": "실행"
      },
      "nl": {
        "Runs": "Uitvoeringen"
      },
      "pl": {
        "Runs": "Uruchomienia"
      },
      "pt-BR": {
        "Runs": "Execuções"
      },
      "pt-PT": {
        "Runs": "Execuções"
      },
      "ro": {
        "Runs": "Rulări"
      },
      "ru": {
        "Runs": "Запуски"
      },
      "sv": {
        "Runs": "Körningar"
      },
      "tr": {
        "Runs": "Çalıştırmalar"
      },
      "uk": {
        "Runs": "Запуски"
      },
      "vi": {
        "Runs": "Chạy"
      },
      "zh-CN": {
        "Runs": "运行"
      },
      "zh-TW": {
        "Runs": "執行"
      }
    }
  )
  plugin.replace("/runs/", RunsPage)
  plugin.menu({
    path: "/runs/",
    title: "Runs",
    icon: ListChecksIcon,
    area: "activity",
    adminOnly: true,
  })
})
